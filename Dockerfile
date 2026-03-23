# Usa uma imagem leve do Python
FROM python:3.11-slim

# Instala o gerenciador de pacotes 'uv'
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

# Define o diretório de trabalho
WORKDIR /app

# Copia os arquivos de dependências
COPY pyproject.toml uv.lock ./

# Instala as dependências (sem criar venv dentro do container para facilitar)
RUN uv sync --frozen --no-cache

# Copia o restante do código
COPY . .

# Expõe a porta que o FastAPI usa
EXPOSE 8000

# Comando para rodar a API
CMD ["uv", "run", "fastapi", "run", "app/main.py", "--host", "0.0.0.0", "--port", "8000"]
