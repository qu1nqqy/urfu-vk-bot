from contextlib import asynccontextmanager
from typing import AsyncGenerator

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from bot.config import settings
from bot.db.models import Admin, Appeal, Base, EmailConfig

engine = create_async_engine(settings.database_url, echo=False)
async_session_factory = async_sessionmaker(engine, expire_on_commit=False)

# Назначения email-адресов по умолчанию
_DEFAULT_EMAILS: list[dict] = [
    {"purpose": "payment", "email": "placeholder@urfu.ru", "description": "Задолженность"},
    {"purpose": "complaint", "email": "placeholder@urfu.ru", "description": "Жалобы и предложения"},
    {"purpose": "fallback", "email": "placeholder@urfu.ru", "description": "Нет моей проблемы"},
    {"purpose": "resettlement", "email": "placeholder@urfu.ru", "description": "Переселение"},
]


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
    await _seed_email_configs()


async def _seed_email_configs() -> None:
    """Заполняет email_configs дефолтными записями, если таблица пустая."""
    async with get_session() as session:
        for row in _DEFAULT_EMAILS:
            existing = await session.scalar(
                select(EmailConfig).where(EmailConfig.purpose == row["purpose"])
            )
            if not existing:
                session.add(EmailConfig(**row))
        await session.commit()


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


# ---------------------------------------------------------------------------
# Email-конфиги
# ---------------------------------------------------------------------------

async def get_email(purpose: str) -> str | None:
    async with get_session() as session:
        cfg = await session.scalar(
            select(EmailConfig).where(EmailConfig.purpose == purpose)
        )
        if cfg and cfg.email != "placeholder@urfu.ru":
            return cfg.email
        return None


async def get_email_raw(purpose: str) -> str | None:
    """Возвращает email включая placeholder (для отображения в /emails)."""
    async with get_session() as session:
        cfg = await session.scalar(
            select(EmailConfig).where(EmailConfig.purpose == purpose)
        )
        return cfg.email if cfg else None


async def set_email(purpose: str, email: str) -> bool:
    """Обновляет email для назначения. Возвращает False если назначение не существует."""
    async with get_session() as session:
        cfg = await session.scalar(
            select(EmailConfig).where(EmailConfig.purpose == purpose)
        )
        if not cfg:
            return False
        cfg.email = email
        await session.commit()
        return True


async def list_email_configs() -> list[EmailConfig]:
    async with get_session() as session:
        result = await session.scalars(select(EmailConfig).order_by(EmailConfig.purpose))
        return list(result.all())
