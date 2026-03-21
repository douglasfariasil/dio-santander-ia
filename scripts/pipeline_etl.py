import pandas as pd
import requests
from requests.exceptions import Timeout
from dotenv import load_dotenv
from google import genai
import os


# --- Configurações do GenAI
API_URL = "http://127.0.0.1:8000"  # Fastapi local
# Obtenha sua chave gratuita em: https://aistudio.google.com/app/apikey

load_dotenv() # Carrega o arquivo .env
api_key = os.getenv("GEMINI_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not api_key or api_key == "GEMINI_API_KEY":
    print("❌ ERRO: Chave API não encontrada! Verifique seu arquivo .env ou o export.")
    exit(1)
else:
    # Mostra só os 4 primeiros dígitos para segurança
    print(f"🔑 Chave detectada (iniciando com: {api_key[:4]}...)")

client = genai.Client(api_key=api_key)


# --- EXTRACT ---
def extract():
    """Lê os IDs do CSV e busca os dados completos na sua API local."""
    print("--- Etapa: EXTRACT ---")
    try:
        df = pd.read_csv("SDW2023.csv")
        user_ids = df["UserID"].tolist()
    except FileNotFoundError:
        print("Erro: Arquivo SDW2023.csv não encontrado na raiz.")
        return []
    
    users = []
    for user_id in user_ids:
        try:
            response = requests.get(f"{API_URL}/users/{user_id}", timeout=5)
            if response.status_code == 200:
                users.append(response.json())
                print(f"Usuário {user_id} extraído com sucesso.")
            else:
                print(f"Aviso: Usuário {user_id} não encontrado na API.")
        except Timeout:
            print(f"Erro: Timeout ao tentar extrair usuário {user_id}.")
        except requests.exceptions.RequestException as e:
            print(f"Erro de conexão no usuário {user_id}: {e}")
    return users

# --- TRANSFORM (Com Gemini) ---
def transform(users):
    """Envia o nome do usuário para o Gemini e gera a mensagem de marketing."""
    print(" --- Etapa: TRANFORM ---")

    # model = genai.GenerativeModel('models/gemini-1.5-flash-latest')

    for user in users:
        print(f"Gerando mensagem para: {user['name']}...")

        prompt = (
            f"Crie uma mensagem de marketing personalizada e curta (máximo 80 caracteres) para {user['name']} sobre a importância dos investimentos."
        )

        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
            )
            news_content = response.text.strip() if response.text else "Invista no seu futuro hoje!"

            user['news'] = [
                {
                    "icon": "https://digitalinnovationone.github.io/"
                    "santander-dev-week-2023-api/icons/credit.svg",
                    "description": news_content
                }
            ]
        except Exception as e:
            print(f"Erro ao gerar mensagem para {user['name']}: {e}")

    return users

# --- LOAD ---
def load(users):
    """Envia os dados atualizados de volta para a sua API via PUT."""
    print("--- Etapa: LOAD ---")
    for user in users:
        try:
            # user_id = user['id']
            # Aqui você enviaria um PUT para sua API para salvar a notícia
            response = requests.put(
                f"{API_URL}/users/{user['id']}", json=user, timeout=5)

            if response.status_code == 200:
                print(
                    f"Sucesso: Mensagem do Gemini salva para {user['name']}!"
                )
            else:
                print(
                    f"Falha ao carregar dado para {user['name']}: {response.status_code}"
                )
                print(f"Detalhe: {response.text}")

        except Timeout:
            print(
                f"Erro: A API demorou muito para responder no Load do usuário {user['id']}."
            )
        except requests.exceptions.RequestException as e:
            print(f"Erro ao enviar dados para {user['name']}: {e}")

# Execução do Pipeline
if __name__ == "__main__":
    print("Iniciando Pipeline ETL (Santander + Gemini)...\n")
    # Extração
    dados_brutos = extract()

    if dados_brutos:
        # Transformação
        dados_com_ia = transform(dados_brutos)
        # Carga
        load(dados_com_ia)

        print("Pipeline finalizado com sucesso!")
    else:
        print("Nenhum dado encontrado para processar")
