from contextlib import asynccontextmanager
from typing import AsyncGenerator

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from bot.config import settings
from bot.db.models import Admin, Appeal, Base

engine = create_async_engine(settings.database_url, echo=False)
async_session_factory = async_sessionmaker(engine, expire_on_commit=False)


@asynccontextmanager
async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with async_session_factory() as session:
        yield session


async def init_db() -> None:
    from pathlib import Path
    from urllib.parse import urlparse

    # Создаём папку для БД если её нет (актуально для data/bot.db)
    db_path = urlparse(settings.database_url.replace("+aiosqlite", "")).path.lstrip("/")
    if db_path and db_path != ":memory:":
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


# ---------------------------------------------------------------------------
# Обращения
# ---------------------------------------------------------------------------

async def save_appeal(vk_id: int, category: str, text: str | None = None) -> None:
    async with get_session() as session:
        session.add(Appeal(vk_id=vk_id, category=category, text=text))
        await session.commit()


# ---------------------------------------------------------------------------
# Администраторы
# ---------------------------------------------------------------------------

async def is_admin(vk_id: int) -> bool:
    async with get_session() as session:
        result = await session.scalar(
            select(Admin).where(Admin.vk_id == vk_id)
        )
        return result is not None


async def bootstrap_admin(vk_id: int) -> None:
    """Добавляет первого администратора из .env если его ещё нет."""
    async with get_session() as session:
        existing = await session.scalar(select(Admin).where(Admin.vk_id == vk_id))
        if not existing:
            session.add(Admin(vk_id=vk_id, added_by=None))
            await session.commit()


async def add_admin(vk_id: int, added_by: int) -> bool:
    """Добавляет администратора. Возвращает False если уже существует."""
    async with get_session() as session:
        existing = await session.scalar(select(Admin).where(Admin.vk_id == vk_id))
        if existing:
            return False
        session.add(Admin(vk_id=vk_id, added_by=added_by))
        await session.commit()
        return True


async def remove_admin(vk_id: int) -> bool:
    """Удаляет администратора. Возвращает False если не найден."""
    async with get_session() as session:
        admin = await session.scalar(select(Admin).where(Admin.vk_id == vk_id))
        if not admin:
            return False
        await session.delete(admin)
        await session.commit()
        return True


async def list_admins() -> list[Admin]:
    async with get_session() as session:
        result = await session.scalars(select(Admin).order_by(Admin.created_at))
        return list(result.all())
