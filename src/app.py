"""Aplicação funcional da Lia em Streamlit (etapa 4 do desafio).

Uso:
    streamlit run src/app.py
"""

import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.assistente import Assistente  # noqa: E402
from src.prompts import MENSAGEM_BOAS_VINDAS  # noqa: E402

st.set_page_config(page_title="Lia - Assistente Virtual de Carreira em TI")

st.title("Lia, assistente virtual de carreira em TI")
st.write(
    "Ajudo profissionais em início de carreira a organizar estudos, "
    "currículo, LinkedIn, GitHub, entrevistas e candidaturas para a "
    "primeira vaga júnior. Respondo apenas com base na minha base de "
    "conhecimento e digo quando não tenho informação suficiente."
)

assistente = Assistente()

with st.sidebar:
    st.header("Temas que eu cubro")
    categorias = sorted({doc.categoria for doc in assistente.documentos})
    for categoria in categorias:
        st.write(f"- {categoria}")
    st.header("Perguntas de exemplo")
    exemplos = [doc.pergunta_exemplo for doc in assistente.documentos[:6]]
    for exemplo in exemplos:
        st.write(f"- {exemplo}")

if "mensagens" not in st.session_state:
    st.session_state.mensagens = [
        {"papel": "assistant", "texto": MENSAGEM_BOAS_VINDAS, "fonte": None}
    ]

for mensagem in st.session_state.mensagens:
    with st.chat_message(mensagem["papel"]):
        st.write(mensagem["texto"])
        if mensagem.get("fonte"):
            st.caption(f"Fonte na base de conhecimento: {mensagem['fonte']}")

pergunta = st.chat_input("Pergunte sobre estudos, currículo, entrevista...")
if pergunta:
    st.session_state.mensagens.append(
        {"papel": "user", "texto": pergunta, "fonte": None}
    )
    with st.chat_message("user"):
        st.write(pergunta)

    resposta = assistente.responder(pergunta)
    with st.chat_message("assistant"):
        st.write(resposta.texto)
        if resposta.fonte_titulo:
            st.caption(
                f"Fonte na base de conhecimento: {resposta.fonte_titulo}"
            )
    st.session_state.mensagens.append(
        {
            "papel": "assistant",
            "texto": resposta.texto,
            "fonte": resposta.fonte_titulo,
        }
    )
