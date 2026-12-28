"""Conversa com a Lia pelo terminal.

Uso:
    python -m src.cli
    python -m src.cli "Como monto meu currículo?"
"""

import sys

from src.assistente import Assistente
from src.prompts import MENSAGEM_BOAS_VINDAS


def responder_e_mostrar(assistente: Assistente, pergunta: str) -> None:
    resposta = assistente.responder(pergunta)
    print(f"\nLia: {resposta.texto}")
    if resposta.fonte_titulo:
        print(f"Fonte: {resposta.fonte_titulo} ({resposta.fonte_id})")


def main() -> None:
    assistente = Assistente()
    if len(sys.argv) > 1:
        responder_e_mostrar(assistente, " ".join(sys.argv[1:]))
        return

    print(MENSAGEM_BOAS_VINDAS)
    print("Digite sua pergunta ou 'sair' para encerrar.")
    while True:
        try:
            pergunta = input("\nVocê: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not pergunta:
            continue
        if pergunta.lower() in {"sair", "exit", "quit"}:
            break
        responder_e_mostrar(assistente, pergunta)


if __name__ == "__main__":
    main()
