from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_get_all_users():
    response = client.get("/users/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_create_user():
    user_data = {"name": "Test User"}
    response = client.post("/users/", json=user_data)
    assert response.status_code == 201
    assert response.json()["name"] == "Test User"


def test_get_user():
    response = client.get("/users/1")
    assert response.status_code == 404
    assert response.json() == {'detail': 'User not found'}


def test_update_user():
    # Payload completo para passar na validação Pydantic (evitar 422) e testar o 404
    user_data = {
        "id": 1,
        "name": "Updated User",
        "account": None,
        "card": None,
        "news": []
    }
    response = client.put("/users/1", json=user_data)
    assert response.status_code == 404


def test_delete_user():
    response = client.delete("/users/1")
    assert response.status_code == 404
    assert response.json() == {'detail': 'User not found'}