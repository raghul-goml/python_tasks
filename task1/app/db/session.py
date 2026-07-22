import asyncio
import os
import re
from collections.abc import AsyncIterator
from functools import lru_cache

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.core.config import settings


if os.name == "nt":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())


def _normalize_database_url(database_url: str) -> str:
    return re.sub(r"^postgresql:", "postgresql+psycopg:", database_url, count=1)


def get_database_url() -> str:
    if not settings.database_url:
        raise RuntimeError("DATABASE_URL is required for database access")

    return _normalize_database_url(settings.database_url)


@lru_cache
def get_engine():
    return create_async_engine(get_database_url(), echo=settings.debug)


@lru_cache
def get_sessionmaker() -> async_sessionmaker[AsyncSession]:
    return async_sessionmaker(
        bind=get_engine(),
        expire_on_commit=False,
        class_=AsyncSession,
    )


async def get_db() -> AsyncIterator[AsyncSession]:
    session_factory = get_sessionmaker()

    async with session_factory() as session:
        yield session