from typing import List

from fastapi import FastAPI, HTTPException, Depends
from fastapi.responses import JSONResponse
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession

from schemas import User, UserCreate
from database import get_session
from models import UserModel, AccountModel, CardModel, NewsModel
import uvicorn


app = FastAPI(title="User Management API", version="1.0.0", description="API para gerenciamento de usuários, contas e cartões")


@app.get("/users/", response_model=List[User])
async def get_all_users(session: AsyncSession = Depends(get_session)):
    """Retorna todos os usuários do banco"""
    result = await session.execute(select(UserModel).options(selectinload(UserModel.account), selectinload(UserModel.card)))
    users = result.scalars().all()
    return users


@app.get("/users/{user_id}", response_model=User)
async def get_user(user_id: int, session: AsyncSession = Depends(get_session)):
    """Retorna um usuário específico por ID"""
    result = await session.execute(
        select(UserModel).where(UserModel.id == user_id).options(selectinload(UserModel.account), selectinload(UserModel.card))
    )
    user = result.scalars().first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@app.post("/users/", status_code=201, response_model=User)
async def create_user(user: UserCreate, session: AsyncSession = Depends(get_session)):
    """Cria um novo usuário com conta e cartão no banco"""
    user_obj = UserModel(name=user.name)

    # Se houver dados de conta no JSON, cria o objeto AccountModel
    if user.account:
        user_obj.account = AccountModel(
            number=user.account.number,
            agency=user.account.agency,
            balance=user.account.balance,
            limit=user.account.limit
        )
        
    # Se houver dados de cartão no JSON, cria o objeto CardModel
    if user.card:
        user_obj.card = CardModel(
            number=user.card.number,
            limit=user.card.limit
        )
    
    session.add(user_obj)
    await session.commit()

    result = await session.execute(select(UserModel).where(UserModel.id == user_obj.id).options(selectinload(UserModel.account), selectinload(UserModel.card)))
    return result.scalars().first()


@app.put("/users/{user_id}", response_model=User)
async def update_user(user_id: int, user: UserCreate, session: AsyncSession = Depends(get_session)):
    """Atualiza um usuário existente no banco"""

    result = await session.execute(select(UserModel).where(UserModel.id == user_id).options(selectinload(UserModel.news)))
    user_obj = result.scalars().first()

    if not user_obj:
        raise HTTPException(status_code=404, detail="User not found")
    
    user_obj.name = user.name

    user_obj.news = [NewsModel(description=n.description, icon=n.icon) for n in user.news]
   
    session.add(user_obj)
    await session.commit()
    await session.refresh(user_obj)
    return user_obj


@app.delete("/users/{user_id}")
async def delete_user(user_id: int, session: AsyncSession = Depends(get_session)):
    """Deleta um usuário do banco"""
    result = await session.execute(select(UserModel).where(UserModel.id == user_id))
    user_obj = result.scalars().first()
    if not user_obj:
        raise HTTPException(status_code=404, detail="User not found")
    await session.delete(user_obj)
    await session.commit()
    return JSONResponse(status_code=200, content={"status": "success", "id": user_id})


@app.get("/teste-json")
async def manual_json():
    return JSONResponse(
        status_code=200, 
        content={"mensagem": "Conexão com o banco dados.db ok!", "status": "sucesso"}
    )


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
