import os
# Переопределение для запуска миграции и создания сессии к тестовой бд
os.environ["POSTGRES_DB"] = "test_db"
os.environ["ELASTICSEARCH_INDEX"] = "test_posts"

import pytest
import pytest_asyncio
from alembic.config import Config
from alembic import command
from asgi_lifespan import LifespanManager
from httpx import ASGITransport, AsyncClient

from app.main import app
from app.services.elastic import client as es_client
from app.config import ES_INDEX as test_index

# function scope - временное решение для изоляции тестов
@pytest.fixture(autouse=True)
def init_db():
    alembic_cfg = Config("alembic.ini")
    command.upgrade(alembic_cfg, "head")
    yield
    command.downgrade(alembic_cfg, "base")

@pytest_asyncio.fixture(scope="session", autouse=True)
async def cleanup_es():
    yield
    await es_client.indices.delete(index=test_index)


@pytest_asyncio.fixture()
async def client():
    async with LifespanManager(app) as manager:
        async with AsyncClient(
            transport=ASGITransport(app=manager.app),
            base_url="http://test"
        ) as client:
            await es_client.indices.refresh(index=test_index)

            yield client
