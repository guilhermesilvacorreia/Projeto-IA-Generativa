import json
import pandas as pd
import streamlit as st
import ollama  
import os

# ============ CONFIGURAÇÃO CLOUD ============
# No terminal, antes de rodar, use: set OLLAMA_API_KEY=sua_chave
# Ou cole sua chave aqui embaixo (menos seguro, mas funciona para o lab)
os.environ["OLLAMA_API_KEY"] = "5588261999a74d9aa3048af208b4f933.VLoeod1tyVaYqi4G8mknzUhS" 

MODELO_CLOUD = "qwen3-vl:235b-cloud" # Nome do modelo cloud da sua print

# Configura o cliente para apontar para a nuvem
client = ollama.Client(
    host="https://ollama.com",
    headers={'Authorization': f'Bearer {os.environ.get("OLLAMA_API_KEY")}'}
)

# ============ CARREGAR DADOS DE CINEMA ============
def load_data():
    with open('./data/perfil_cinefilo.json', 'r', encoding='utf-8') as f:
        perfil = json.load(f)
    with open('./data/catalogo_curadoria.json', 'r', encoding='utf-8') as f:
        catalogo = json.load(f)
    assistidos = pd.read_csv('./data/filmes_assistidos.csv')
    return perfil, catalogo, assistidos

perfil, catalogo, assistidos = load_data()

# ============ SYSTEM PROMPT E CONTEXTO ============
contexto = f"Usuário {perfil['nome']} assina {perfil['plataformas_assinadas']}. Já viu: {assistidos['titulo'].tolist()}."
SYSTEM_PROMPT = "Você é o Lumière, sommelier de cinema. Use metáforas de filme, sem spoilers e recomende apenas o que o usuário pode ver."

# ============ FUNÇÃO DE CHAT ============
def perguntar_ao_lumiere(msg):
    try:
        response = client.chat(
            model=MODELO_CLOUD,
            messages=[
                {'role': 'system', 'content': SYSTEM_PROMPT + contexto},
                {'role': 'user', 'content': msg},
            ]
        )
        return response['message']['content']
    except Exception as e:
        return f"Corta! Erro na nuvem do Ollama: {e}"

# ============ INTERFACE STREAMLIT ============
st.title("🎬 Lumière: Sommelier Cloud")
st.markdown(f"Conectado ao modelo: `{MODELO_CLOUD}`")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Qual a boa de hoje?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.spinner("Consultando os astros na nuvem..."):
        resposta = perguntar_ao_lumiere(prompt)
        st.session_state.messages.append({"role": "assistant", "content": resposta})
        with st.chat_message("assistant"):
            st.markdown(resposta)