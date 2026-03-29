from contextlib import asynccontextmanager
from typing import Any, AsyncGenerator

from sqlalchemy.ext.asyncio import (
    AsyncAttrs,
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import DeclarativeBase

from config import settings


class Base(AsyncAttrs, DeclarativeBase):
    """Базовый декларативный класс для всех ORM-моделей."""

    pass


class _Database:
    """Менеджер асинхронного подключения к базе данных."""

    def __init__(self):
        """Инициализирует менеджер БД."""
        self._engine: AsyncEngine | None = None
        self._session_maker: async_sessionmaker[AsyncSession] | None = None

    def is_init(self) -> bool:
        """Проверяет, инициализирован ли менеджер БД."""
        return self._session_maker is not None

    async def initialize(self):
        """Создает AsyncEngine и фабрику асинхронных сессий."""
        if self._engine is None:
            self._engine = create_async_engine(
                str(settings.postgres_dsn),
                echo=settings.DB_ECHO,
            )
            self._session_maker = async_sessionmaker(
                bind=self._engine,
                autoflush=False,
                class_=AsyncSession,
                expire_on_commit=False,
            )

    async def dispose(self) -> None:
        """Освобождает ресурсы AsyncEngine и сбрасывает состояние менеджера."""
        if self._engine:
            await self._engine.dispose()
            self._engine = None
            self._session_maker = None

    @asynccontextmanager
    async def session(self) -> AsyncGenerator[AsyncSession, None]:
        """Открывает асинхронную сессию БД с управлением транзакцией."""
        if not self._session_maker:
            raise RuntimeError('Database not initialized. Call `initialize()` first.')

        async with self._session_maker() as session:
            try:
                yield session
                await session.commit()
            except Exception:
                await session.rollback()
                raise


db = _Database()


@asynccontextmanager
async def _db_engine_context() -> AsyncGenerator[None, Any]:
    """Временный контекст жизненного цикла engine."""
    await db.initialize()
    try:
        yield
    finally:
        await db.dispose()


@asynccontextmanager
async def _async_noop() -> AsyncGenerator[None, None]:
    """Пустой асинхронный context manager.

    Нужен как заглушка в конструкциях `async with`, когда дополнительный lifecycle-контекст не требуется.
    """
    yield


async def get_db_session() -> AsyncGenerator[AsyncSession, Any]:
    """Предоставляет асинхронную сессию БД.

    Если менеджер БД еще не инициализирован, временно поднимает engine на время работы с сессией.
    """
    engine_context = _db_engine_context() if not db.is_init() else _async_noop()

    async with engine_context:
        async with db.session() as session:
            yield session


db_session_context = asynccontextmanager(get_db_session)
