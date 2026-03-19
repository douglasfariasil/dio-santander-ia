import os
from pathlib import Path
from typing import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker, declarative_base


BASE_DIR = Path(__file__).resolve().parent
DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite+aiosqlite:///{BASE_DIR}/dados.db")


engine: AsyncEngine = create_async_engine(DATABASE_URL, echo=False, future=True)

async_session = sessionmaker(
    engine, class_=AsyncSession, expire_on_commit=False, autoflush=False
)

Base = declarative_base()


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    """Dependency that yields a SQLAlchemy AsyncSession.

    Use in FastAPI endpoints with: `session: AsyncSession = Depends(get_session)`
    """
    async with async_session() as session:
        yield session


async def init_db() -> None:
    """Cria tabelas definidas em modelos que herdam de `Base`.

    Chame isso em um script de inicialização ou no startup event da FastAPI.
    """
    # Importa os modelos aqui para garantir que as tabelas sejam registradas
    # sem criar dependências circulares no momento do import

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
