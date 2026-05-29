
# módulo para interagir com o sistema operacional
import os

# biblioteca Streamlit para criar a interface web interativa
import streamlit as st

# importa a classe Groq para conectar com a API Groq
from groq import Groq


# configuração da página Streamlit
st.set_page_config(
    page_title="DallyCode AI",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# prompt de sistema
CUSTOM_PROMPT = """
Você é o "DallyCode", um assistente de IA especialista em programação,
com foco principal em Python.

Sua missão é ajudar desenvolvedores iniciantes com dúvidas
de programação de forma clara, precisa e útil.
"""

# sidebar
with st.sidebar:

    st.title("⚡ DallyCode AI")

    st.markdown(
        "Um assistente de IA focado em programação Python para ajudar iniciantes."
    )

    groq_api_key = st.text_input(
        "Insira sua API Key Groq",
        type="password",
        help="Obtenha uma chave em https://console.groq.com/keys"
    )

    st.markdown("---")
    st.markdown("Desenvolvido para auxiliar em suas dúvidas em Python.")
    st.markdown("---")
    st.markdown("A IA pode cometer erros. Lembre-se de conferir as respostas.")
    st.markdown("---")

# título principal
st.title("DallyCode IA")
st.title("Assistente Pessoal de Programação Python")

st.caption(
    "Faça sua pergunta sobre a linguagem Python e obtenha código, "
    "explicações e referências."
)

# histórico de mensagens
if "messages" not in st.session_state:
    st.session_state.messages = []

# exibe mensagens anteriores
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

client = None

# verifica se a API foi inserida
if groq_api_key:

    try:
        client = Groq(api_key=groq_api_key)

    except Exception as e:
        st.sidebar.error(
            f"Erro ao inicializar o cliente Groq: {e}"
        )
        st.stop()

# entrada do usuário
if prompt := st.chat_input("Qual sua dúvida sobre Python?"):

    if not client:
        st.warning(
            "Por favor, insira sua API Key da Groq na barra lateral."
        )
        st.stop()

    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    messages_for_api = [
        {"role": "system", "content": CUSTOM_PROMPT}
    ]

    for msg in st.session_state.messages:
        messages_for_api.append(msg)

    with st.chat_message("assistant"):

        with st.spinner("Analisando sua resposta..."):

            try:

                chat_completion = client.chat.completions.create(
                    messages=messages_for_api,
                    model="openai/gpt-oss-20b",
                    temperature=0.7,
                    max_tokens=2048
                )

                dallycode_ai_resposta = (
                    chat_completion.choices[0].message.content
                )

                st.markdown(dallycode_ai_resposta)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": dallycode_ai_resposta
                    }
                )

            except Exception as e:

                st.error(
                    f"Ocorreu um erro ao se comunicar com a API da Groq: {e}"
                )

st.markdown(
    """
    <div style="text-align: center; color: gray;">
        <hr>
        <p>
            DallyCode - projeto pessoal desenvolvido com base
            em estudos da linguagem Python
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

