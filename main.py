from fastapi import FastAPI
from fastapi.responses import JSONResponse
import uvicorn

# Simula a extração de dados (substituindo o GET da API)
app = FastAPI()

# Retrieve a list of all registered users
# responseCode = "200", description = "Operation successful"
@app.get("/api/users")
async def get_users():
    """Simulates retrieving all users"""
    return JSONResponse(content={
        "message": "Users retrieved successfully",
        "status": "success",
        "data": [
            {"id": 1, "name": "User 1"},
            {"id": 2, "name": "User 2"}
        ]
    })

# Retrieve a specific user by ID
# responseCode = "200", description = "Operation successful"),
# responseCode = "404", description = "User not found")
@app.get("/api/users/{user_id}")
async def get_user(user_id: int):
    """Simulates retrieving a specific user"""
    return JSONResponse(content={
        "message": "User retrieved successfully",
        "status": "success",
        "data": {"id": user_id, "name": f"User {user_id}"}
    })

# Crie um novo usuário e retorne os dados do usuário criado.
# responseCode = "201", description = "User created successfully"),
# responseCode = "404", description = "Invalid user data")
@app.post("/api/users")
async def create_user(user: dict):
    """Simulates user creation"""
    return JSONResponse(content={
        "status": "success",
        "data": user
    })

# Atualizar os dados de um usuário existente com base em seu ID.
# responseCode = "204", description = "User updated successfully"
# responseCode = "404", description = "User not found"
# responseCode = "422", description = "Invalid user data provided"
@app.put("/api/users/{user_id}")
async def update_user(user_id: int, user: dict):
    """Simulates user update"""
    return JSONResponse(content={
        "status": "success",
        "data": {**user, "id": user_id}
    })

# Delete an existing user based on its ID
# responseCode = "200", description = "User deleted successfully"
# responseCode = "404", description = "User not found"
@app.delete("/api/users/{user_id}")
async def delete_user(user_id: int):
    """Simulates user deletion"""
    return JSONResponse(content={
        "status": "success",
        "data": {"id": user_id}
    })

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)


    # class Account:
    #     """Represents a user account"""
    #     def __init__(self, id: int, balance: float, limit: float):
    #         self.id = id
    #         self.balance = balance
    #         self.limit = limit

    # class Feature:
    #     """Represents a user feature"""
    #     def __init__(self, id: int, name: str, description: str):
    #         self.id = id
    #         self.name = name
    #         self.description = description

    # class Card:
    #     """Represents a user card"""
    #     def __init__(self, id: int, number: str, limit: float):
    #         self.id = id
    #         self.number = number
    #         self.limit = limit

    # class News:
    #     """Represents news for a user"""
    #     def __init__(self, id: int, title: str, description: str):
    #         self.id = id
    #         self.title = title
    #         self.description = description

    # class User:
    #     """Represents a user with account, features, card, and news"""
    #     def __init__(self, name: str, account: Account, features: list[Feature], card: Card, news: list[News]):
    #         self.name = name
    #         self.account = account
    #         self.features = features
    #         self.card = card
    #         self.news = news
