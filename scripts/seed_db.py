import asyncio
import os
import sys

from database import init_db, get_session
from models import UserModel, AccountModel, CardModel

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
        await session.execute(text('DELETE FROM cards'))
        await session.execute(text('DELETE FROM accounts'))
        await session.execute(text('DELETE FROM users'))
        # insere dados de exemplo
        u1 = UserModel(name='Devweekerson')
        u1.account = AccountModel(number='01.097954-4', agency='2030', balance=624.12, limit=1000.0)
        u1.card = CardModel(number='xxxx xxxx xxxx 1111', limit=2000.0)

        u2 = UserModel(name='User 2')

        session.add_all([u1, u2])
        await session.commit()
        print('Seed concluído')
        break


if __name__ == '__main__':
    asyncio.run(seed())
