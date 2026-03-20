import pytest
from httpx import AsyncClient, ASGITransport
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

# Importações do projeto
from app.main import app
from app.database import Base, get_session

# -----------------------------------------------------------------------------
# Configuração do Ambiente de Teste
# -----------------------------------------------------------------------------

# Usa SQLite em memória para testes isolados e rápidos
TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"

# Configura a engine com StaticPool para permitir reuso da conexão em memória no mesmo loop
test_engine = create_async_engine(
    TEST_DATABASE_URL, 
    poolclass=StaticPool, 
    echo=False
)

TestingSessionLocal = sessionmaker(
    bind=test_engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False
)

# Fixture: Cria o banco e a sessão para CADA teste (escopo de função)
@pytest.fixture(scope="function")
async def session():
    # Cria tabelas
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    async with TestingSessionLocal() as session:
        yield session
    
    # Remove tabelas (limpeza)
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

# Fixture: Cliente HTTP com a dependência de sessão sobrescrita
@pytest.fixture(scope="function")
async def client(session):
    # Define o override usando a sessão criada na fixture acima
    async def override_get_session():
        yield session
    
    app.dependency_overrides[get_session] = override_get_session
    
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac
        
    # Limpa o override após o teste para não afetar outros
    app.dependency_overrides.clear()

# -----------------------------------------------------------------------------
# Casos de Teste (Test Cases)
# -----------------------------------------------------------------------------

@pytest.mark.asyncio
async def test_create_user(client):
    """Testa a criação de um usuário com conta e cartão."""
    payload = {
        "name": "Douglas Teste",
        "account": {
            "number": "12345-6",
            "agency": "0001",
            "balance": 1500.00,
            "limit": 500.00
        },
        "card": {
            "number": "1111 2222 3333 4444",
            "limit": 1000.00
        },
        "news": []
    }
    response = await client.post("/users/", json=payload)
    
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Douglas Teste"
    assert data["account"]["number"] == "12345-6"
    assert "id" in data

@pytest.mark.asyncio
async def test_read_users(client):
    """Testa a listagem de usuários."""
    # Cria um usuário para garantir que a lista não esteja vazia
    await client.post("/users/", json={"name": "User List", "news": []})
    
    response = await client.get("/users/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) >= 1

@pytest.mark.asyncio
async def test_read_user_by_id(client):
    """Testa a busca de um usuário específico."""
    payload = {"name": "Busca ID", "news": []}
    create_res = await client.post("/users/", json=payload)
    user_id = create_res.json()["id"]

    response = await client.get(f"/users/{user_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "Busca ID"

@pytest.mark.asyncio
async def test_update_user(client):
    """Testa a atualização de um usuário (PUT)."""
    payload = {"name": "Antes Update", "news": []}
    create_res = await client.post("/users/", json=payload)
    user_data = create_res.json()
    user_id = user_data["id"]

    user_data["name"] = "Depois Update"
    user_data["news"] = [{"icon": "https://fake.icon", "description": "Nova News"}]
    
    response = await client.put(f"/users/{user_id}", json=user_data)
    assert response.status_code == 200
    
    updated_data = response.json()
    assert updated_data["name"] == "Depois Update"
    assert updated_data["news"][0]["description"] == "Nova News"

@pytest.mark.asyncio
async def test_delete_user(client):
    """Testa a remoção de um usuário."""
    payload = {"name": "To Delete"}
    create_res = await client.post("/users/", json=payload)
    user_id = create_res.json()["id"]

    response = await client.delete(f"/users/{user_id}")
    assert response.status_code == 200
    
    response_get = await client.get(f"/users/{user_id}")
    assert response_get.status_code == 404

@pytest.mark.asyncio
async def test_dashboard_page(client):
    """Testa se a página HTML do dashboard carrega corretamente."""
    response = await client.get("/dashboard/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]