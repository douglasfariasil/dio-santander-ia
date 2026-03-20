# 🏦 Santander Dev Week 2023 - ETL com Python & IA Generativa

Este projeto é uma API robusta desenvolvida com **FastAPI** que realiza um processo de ETL (Extract, Transform, Load) integrado ao **Google Gemini AI** para gerar mensagens de investimento personalizadas.

## 🛠️ Tecnologias Utilizadas

- **Backend:** FastAPI (Assíncrono)
- **Banco de Dados:** SQLite com SQLAlchemy (Async)
- **IA:** Google Gemini 1.5 Flash
- **Gerenciador de Pacotes:** `uv` (Astral)
- **Interface:** Jinja2 Templates (Dashboard)

## 📁 Estrutura do Projeto

```text
.
├── app/                # Lógica da API (Models, Schemas, Database)
├── scripts/            # Automações (Seed e Pipeline ETL)
├── templates/          # Dashboard Visual
├── SDW2023.csv         # Fonte de dados para o ETL
└── dados.db            # Banco SQLite (gerado automaticamente)
```
