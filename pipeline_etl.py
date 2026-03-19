import pandas as pd
import requests
import google.generativeai as genai
import os


# --- Configurações do GenAI
API_URL = "http://127.0.0.1:8000"  # Fastapi local
GEMINI_API_KEY = "SUA_CHAVE_AQUI"  # Substitua pela sua chave de API do Gemini

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

# --- EXTRACT ---
def extract():
    df = pd.read_csv("SDW2023.csv")
    user_ids = df["UserID"].tolist()
    users = []
    for user_id in user_ids:
        response = requests.get(f"{API_URL}/users/{user_id}")
        if response.status_code == 200:
            users.append(response.json())
    return users

# --- TRANSFORM (Com Gemini) ---
def transform(users):
    for user in users:
        prompt = f"Você é um especialista em marketing bancário. Crie uma mensagem curta (máximo 100 caracteres) para o cliente {user['name']} sobre a importância de investir."
        response = model.generate_content(prompt)

        # Simulando a estrutura de 'news'
        nova_noticia = response.text.strip()
        print(f"Mensagem para {user['name']}: {nova_noticia}")
        user["news_generated"] = nova_noticia
    return users

# --- LOAD ---
def load(users):
    for user in users:
        # Aqui você enviaria um PUT para sua API para salvar a notícia
        response = requests.put(f"{API_URL}/users/{user['id']}", json=user)
        if response.status_code == 200:
            print(f"Sucesso: Mensagem do Gemini salva para {user['name']}!")
        else:
            print(f"Erro ao salvar para {user['name']}: {response.text}")

# Execução
if __name__ == "__main__":
    print("Iniciando ETL...")
    dados_extraidos = extract()
    dados_transformados = transform(dados_extraidos)
    load(dados_transformados)
    print("ETL concluído!")
