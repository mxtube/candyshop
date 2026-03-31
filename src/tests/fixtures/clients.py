from typing import Any, AsyncGenerator

import pytest_asyncio
from httpx import ASGITransport, AsyncClient

from main import app, lifespan


@pytest_asyncio.fixture
async def test_client() -> AsyncGenerator[AsyncClient, Any]:
    transport = ASGITransport(app=app, raise_app_exceptions=False)
    async with lifespan(app), AsyncClient(transport=transport, base_url='http://testserver') as client:
        yield client  # noqa: ASYNC119
