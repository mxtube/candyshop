from typing import Any, AsyncGenerator

import pytest_asyncio
from sqlalchemy import delete
from sqlalchemy.ext.asyncio import AsyncSession

import database.helper as db_helper
from database.models import Users


@pytest_asyncio.fixture
async def db_engine() -> AsyncGenerator[None, Any]:
    await db_helper.db.initialize()
    yield
    await db_helper.db.dispose()


@pytest_asyncio.fixture
async def db_session(db_engine: None) -> AsyncGenerator[AsyncSession, Any]:
    async with db_helper.db_session_context() as session:
        yield session


@pytest_asyncio.fixture
async def users_cleaner(db_session: AsyncSession) -> AsyncGenerator[Users, Any]:
    try:
        yield
    finally:
        await db_session.rollback()
        async with db_session.begin():
            await db_session.execute(delete(Users))
