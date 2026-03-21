# 🏦 Santander Dev Week 2023 - ETL & IA Generativa

Este projeto simula um ecossistema bancário simplificado, integrando uma API robusta com um pipeline de dados que utiliza a inteligência artificial do **Google Gemini** para personalizar a experiência do usuário.

## 🎯 Objetivo

Demonstrar um fluxo completo de Engenharia de Dados:

1.  **Extract**: Recuperar dados de usuários de uma API REST baseada em banco de dados SQL.
2.  **Transform**: Utilizar IA Generativa para criar mensagens de marketing personalizadas.
3.  **Load**: Atualizar o banco de dados com as novas informações processadas.

## 🏗️ Arquitetura do Sistema

```mermaid
graph LR
    A[SDW2023.csv] --> B(Pipeline ETL)
    B --> C{FastAPI}
    C --> D[(SQLite)]
    B --> E[Google Gemini AI]
    E --> B
    C --> F[Web Dashboard]

🛠️ Tecnologias
Linguagem: Python 3.11+

Framework API: FastAPI (Totalmente Assíncrono)

Banco de Dados: SQLAlchemy + aiosqlite

Gerenciador de Pacotes: uv (Astral)

IA: Google Gemini 1.5 Flash

Frontend: Jinja2 Templates + HTML/CSS

📂 Organização de Pastas
/app: Núcleo da API (Models, Schemas, Database).

/scripts: Scripts de automação (Seed do banco e Pipeline ETL).

/templates: Visual do Dashboard.

🚀 Como Executar
1. Pré-requisitos
Certifique-se de ter o uv instalado. Configure sua chave do Gemini em um arquivo .env:

GEMINI_API_KEY=sua_chave_aqui

2. Iniciar a API

uv run fastapi dev app/main.py

3. Resetar e Processar o ETL

Em outro terminal, execute o fluxo completo:

# Limpa o banco e roda o processo de IA

uv run python -m scripts.seed_db && uv run python scripts/pipeline_etl.py

4. Resultados
Swagger UI: http://127.0.0.1:8000/docs

Dashboard: http://127.0.0.1:8000/dashboard/

Desenvolvido por Douglas Faria
```

## 📁 Estrutura do Projeto FastAPI

![Descrição da Imagem](assets/img/IMG2.png)

## 📁 Estrutura do Projeto Pipeline ETL Web Dashboard

![Descrição da Imagem](assets/img/IMG3.png)

### Agora com a mensagem

![Descrição da Imagem](assets/img/IMG4.png)
