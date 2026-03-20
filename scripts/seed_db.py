import asyncio
import os
import sys

# Adiciona a raiz do projeto ao sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.database import init_db, get_session
from app.models import UserModel

from sqlalchemy import text

# Garante que o diretório do projeto está no sys.path quando executado como
# script: python scripts/seed_db.py
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)


async def seed():
    await init_db()
    async for session in get_session():
        # limpa tabelas (apenas para desenvolvimento)
        await session.execute(text('DELETE FROM news'))
        await session.execute(text('DELETE FROM cards'))
        await session.execute(text('DELETE FROM accounts'))
        await session.execute(text('DELETE FROM users'))

        # insere dados de exemplo
        u1 = UserModel(id=1, name='Devweekerson')
        u2 = UserModel(id=2, name='Hudson')
        u3 = UserModel(id=3, name='Mônica')

        session.add_all([u1, u2, u3])
        await session.commit()
        print('✅ Banco resetado! IDs criados: 1, 2 e 3.')
        break


if __name__ == '__main__':
    asyncio.run(seed())
