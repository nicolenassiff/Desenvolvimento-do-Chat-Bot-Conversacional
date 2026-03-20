import streamlit as st
import os
from chat_bot import resposta_bot

# CONFIGURAÇÃO - título
st.set_page_config(
    page_title="UNIVILLE IA",
    layout="centered"
)

st.title("My Chat-IA")

# SIDEBAR
with st.sidebar:
    st.markdown("## Configurações")
    st.markdown("---")

    groq_key = st.text_input(
        "Groq API Key",
        type="password",
        placeholder="API_...",
        help="Crie sua chave em console.groq.com/keys"
    )

st.markdown("---")

# CONTEXTO
contexto = st.text_area(
    "Contexto do Assistente",
    value="Você é um assistente da Univille. Explique de forma clara e didática.",
    height=150
)

# MODELO
modelo = st.selectbox(
    "Modelo Groq",
    [
        "llama-3.3-70b-versatile",
        "llama3-8b-8192",
        "mixtral-8x7b-32768"
    ]
)

# MEMÓRIA
if "mensagens" not in st.session_state:
    st.session_state.mensagens = []

# API KEY
if groq_key:

    os.environ["GROQ_API_KEY"] = groq_key

    # MOSTRAR HISTÓRICO
    for msg in st.session_state.mensagens:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # PERGUNTA
    pergunta = st.chat_input("Digite sua pergunta...")

    if pergunta:
        # MOSTRAR PERGUNTA
        with st.chat_message("user"):
            st.markdown(pergunta)

        # SALVAR PERGUNTA
        st.session_state.mensagens.append({
            "role": "user",
            "content": pergunta
        })

        # MONTAR PROMPT
        mensagens_modelo = [("system", contexto)]
        mensagens_modelo += [
            (msg["role"], msg["content"])
            for msg in st.session_state.mensagens
        ]

        # CHATBOT
        resposta = resposta_bot(mensagens_modelo, modelo)

        # MOSTRAR RESPOSTA
        with st.chat_message("assistant"):
            st.markdown(resposta)

        # SALVAR RESPOSTA
        st.session_state.mensagens.append({
            "role": "assistant",
            "content": resposta
        })

else:
    st.warning("⚠️ Insira sua API Key na barra lateral.")