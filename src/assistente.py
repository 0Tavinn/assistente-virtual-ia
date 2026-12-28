"""Núcleo do assistente virtual Lia.

Fluxo:
1. Carrega a base de conhecimento (data/base_conhecimento.json).
2. Busca o documento mais relevante para a pergunta, com pontuação por
   palavras-chave, título e conteúdo (sem depender de bibliotecas externas).
3. Se a pontuação ficar abaixo do limiar, admite que não tem informação
   suficiente em vez de inventar uma resposta.
4. Se houver chave da OpenRouter no ambiente, pede ao modelo de linguagem
   para reescrever a resposta usando apenas o documento encontrado e os
   prompts de src/prompts.py. Se a chamada falhar, usa o texto do documento.
"""

from __future__ import annotations

import json
import os
import re
import unicodedata
import urllib.request
from dataclasses import dataclass
from pathlib import Path

from src.prompts import MENSAGEM_SEM_INFORMACAO, PROMPT_SISTEMA, PROMPT_USUARIO

RAIZ = Path(__file__).resolve().parent.parent
CAMINHO_BASE = RAIZ / "data" / "base_conhecimento.json"

LIMIAR_MINIMO = 3.0

PALAVRAS_VAZIAS = {
    "a", "ao", "aos", "as", "com", "como", "da", "das", "de", "do", "dos",
    "e", "em", "eu", "me", "meu", "minha", "na", "nas", "no", "nos", "o",
    "os", "para", "por", "que", "se", "sem", "um", "uma", "uns", "umas",
    "voce", "quero", "preciso", "devo", "qual", "quais", "quando", "onde",
    "isso", "esse", "essa", "este", "esta", "sobre", "mais", "muito",
}


def normalizar(texto: str) -> str:
    """Remove acentos, baixa a caixa e mantém só letras, números e espaços."""
    sem_acento = unicodedata.normalize("NFKD", texto)
    sem_acento = "".join(c for c in sem_acento if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9 ]", " ", sem_acento.lower())


def tokenizar(texto: str) -> list[str]:
    return [
        token
        for token in normalizar(texto).split()
        if len(token) > 2 and token not in PALAVRAS_VAZIAS
    ]


@dataclass
class Documento:
    id: str
    titulo: str
    categoria: str
    palavras_chave: list[str]
    pergunta_exemplo: str
    resposta: str
    proximo_passo: str


@dataclass
class Resposta:
    texto: str
    fonte_id: str | None
    fonte_titulo: str | None
    pontuacao: float
    encontrou: bool
    via_modelo: bool = False


def carregar_base(caminho: Path = CAMINHO_BASE) -> list[Documento]:
    dados = json.loads(caminho.read_text(encoding="utf-8"))
    return [Documento(**doc) for doc in dados["documentos"]]


def pontuar(pergunta: str, documento: Documento) -> float:
    pergunta_norm = normalizar(pergunta)
    tokens = set(tokenizar(pergunta))
    if not tokens:
        return 0.0

    pontos = 0.0

    # Expressão-chave completa presente na pergunta vale mais. A busca usa
    # fronteira de palavra para "dio" não casar dentro de "remédio".
    for chave in documento.palavras_chave:
        chave_norm = normalizar(chave).strip()
        if chave_norm and re.search(
            rf"\b{re.escape(chave_norm)}\b", pergunta_norm
        ):
            pontos += 4.0
        else:
            pontos += 1.5 * len(tokens & set(tokenizar(chave)))

    pontos += 2.0 * len(tokens & set(tokenizar(documento.titulo)))
    pontos += 1.0 * len(tokens & set(tokenizar(documento.pergunta_exemplo)))
    pontos += 0.3 * len(tokens & set(tokenizar(documento.resposta)))
    return pontos


def buscar(pergunta: str, documentos: list[Documento]) -> tuple[Documento | None, float]:
    melhor: Documento | None = None
    melhor_pontos = 0.0
    for documento in documentos:
        pontos = pontuar(pergunta, documento)
        if pontos > melhor_pontos:
            melhor, melhor_pontos = documento, pontos
    return melhor, melhor_pontos


def _carregar_env() -> None:
    """Lê um .env local simples, sem sobrescrever variáveis já definidas."""
    caminho = RAIZ / ".env"
    if not caminho.exists():
        return
    for linha in caminho.read_text(encoding="utf-8").splitlines():
        linha = linha.strip()
        if not linha or linha.startswith("#") or "=" not in linha:
            continue
        chave, valor = linha.split("=", 1)
        os.environ.setdefault(chave.strip(), valor.strip().strip('"').strip("'"))


def _reescrever_com_modelo(pergunta: str, documento: Documento) -> str | None:
    _carregar_env()
    chave = os.environ.get("OPENROUTER_API_KEY", "").strip()
    if not chave:
        return None
    modelo = os.environ.get("OPENROUTER_MODEL", "openai/gpt-4o-mini").strip()

    corpo = json.dumps(
        {
            "model": modelo,
            "messages": [
                {"role": "system", "content": PROMPT_SISTEMA},
                {
                    "role": "user",
                    "content": PROMPT_USUARIO.format(
                        titulo=documento.titulo,
                        categoria=documento.categoria,
                        resposta=documento.resposta,
                        proximo_passo=documento.proximo_passo,
                        pergunta=pergunta,
                    ),
                },
            ],
            "temperature": 0.3,
        }
    ).encode("utf-8")

    requisicao = urllib.request.Request(
        "https://openrouter.ai/api/v1/chat/completions",
        data=corpo,
        headers={
            "Authorization": f"Bearer {chave}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(requisicao, timeout=30) as resposta_http:
            dados = json.loads(resposta_http.read().decode("utf-8"))
        texto = dados["choices"][0]["message"]["content"].strip()
        return texto or None
    except Exception:
        return None


class Assistente:
    def __init__(self, documentos: list[Documento] | None = None, usar_modelo: bool = True):
        self.documentos = documentos if documentos is not None else carregar_base()
        self.usar_modelo = usar_modelo

    def responder(self, pergunta: str) -> Resposta:
        documento, pontos = buscar(pergunta, self.documentos)
        if documento is None or pontos < LIMIAR_MINIMO:
            return Resposta(
                texto=MENSAGEM_SEM_INFORMACAO,
                fonte_id=None,
                fonte_titulo=None,
                pontuacao=pontos,
                encontrou=False,
            )

        texto_modelo = (
            _reescrever_com_modelo(pergunta, documento) if self.usar_modelo else None
        )
        if texto_modelo:
            return Resposta(
                texto=texto_modelo,
                fonte_id=documento.id,
                fonte_titulo=documento.titulo,
                pontuacao=pontos,
                encontrou=True,
                via_modelo=True,
            )

        texto = f"{documento.resposta}\n\nPróximo passo: {documento.proximo_passo}"
        return Resposta(
            texto=texto,
            fonte_id=documento.id,
            fonte_titulo=documento.titulo,
            pontuacao=pontos,
            encontrou=True,
        )
