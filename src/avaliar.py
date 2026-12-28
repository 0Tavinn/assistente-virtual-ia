"""Avaliação do assistente (etapa 5 do desafio).

Roda as perguntas de data/perguntas_avaliacao.json sem chamar o modelo de
linguagem, para medir só a qualidade da busca na base de conhecimento:

- Acurácia de recuperação: nas perguntas dentro do escopo, quantas vezes o
  documento recuperado é o esperado.
- Recusa correta: nas perguntas fora do escopo, quantas vezes o assistente
  admite que não tem informação em vez de inventar.
- Acurácia geral: acertos sobre o total de perguntas.

Uso:
    python -m src.avaliar
"""

import json
from pathlib import Path

from src.assistente import Assistente, RAIZ


def avaliar(caminho: Path = RAIZ / "data" / "perguntas_avaliacao.json") -> dict:
    dados = json.loads(caminho.read_text(encoding="utf-8"))
    assistente = Assistente(usar_modelo=False)

    detalhes = []
    acertos_escopo = total_escopo = 0
    recusas_corretas = total_fora = 0

    for item in dados["perguntas"]:
        resposta = assistente.responder(item["pergunta"])
        esperado = item["esperado"]
        if esperado == "fora_de_escopo":
            total_fora += 1
            acertou = not resposta.encontrou
            recusas_corretas += int(acertou)
            obtido = resposta.fonte_id or "fora_de_escopo"
        else:
            total_escopo += 1
            acertou = resposta.fonte_id == esperado
            acertos_escopo += int(acertou)
            obtido = resposta.fonte_id or "fora_de_escopo"
        detalhes.append(
            {
                "pergunta": item["pergunta"],
                "esperado": esperado,
                "obtido": obtido,
                "pontuacao": round(resposta.pontuacao, 2),
                "acertou": acertou,
            }
        )

    total = total_escopo + total_fora
    acertos = acertos_escopo + recusas_corretas
    return {
        "total_perguntas": total,
        "perguntas_no_escopo": total_escopo,
        "acertos_no_escopo": acertos_escopo,
        "acuracia_recuperacao": acertos_escopo / total_escopo if total_escopo else 0,
        "perguntas_fora_de_escopo": total_fora,
        "recusas_corretas": recusas_corretas,
        "taxa_recusa_correta": recusas_corretas / total_fora if total_fora else 0,
        "acuracia_geral": acertos / total if total else 0,
        "detalhes": detalhes,
    }


def main() -> None:
    resultado = avaliar()
    print("Avaliação da Lia (busca na base de conhecimento, sem modelo)")
    print(f"Perguntas no escopo: {resultado['acertos_no_escopo']}/"
          f"{resultado['perguntas_no_escopo']} "
          f"({resultado['acuracia_recuperacao']:.0%})")
    print(f"Recusas corretas fora do escopo: {resultado['recusas_corretas']}/"
          f"{resultado['perguntas_fora_de_escopo']} "
          f"({resultado['taxa_recusa_correta']:.0%})")
    print(f"Acurácia geral: {resultado['acuracia_geral']:.0%} "
          f"em {resultado['total_perguntas']} perguntas")
    erros = [d for d in resultado["detalhes"] if not d["acertou"]]
    if erros:
        print("\nErros:")
        for erro in erros:
            print(f"- {erro['pergunta']} | esperado: {erro['esperado']} | "
                  f"obtido: {erro['obtido']} | pontuação: {erro['pontuacao']}")
    else:
        print("\nNenhum erro nas perguntas de avaliação.")


if __name__ == "__main__":
    main()
