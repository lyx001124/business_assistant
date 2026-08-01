from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from types import SimpleNamespace

import pytest
from httpx import ASGITransport, AsyncClient

from backend.config.settings import Settings
from backend.main import create_app


class FakeContainer:
    def __init__(self) -> None:
        self.settings = SimpleNamespace(deepseek_configured=True)
        self.docs = SimpleNamespace(
            ping=lambda: True,
            reindex=lambda: {"files": 1, "chunks": 2},
            list_documents=lambda: [{"source": "orders.md"}],
            search=lambda query, limit=5: [{"content": "GET /orders", "metadata": {"source": "orders.md"}, "score": 1.0}],
        )
        self.database = SimpleNamespace(ping=self._true)
        self.redis = SimpleNamespace(ping=self._true)
        self.agent = SimpleNamespace(redis_checkpoint_ready=True)

    async def _true(self) -> bool:
        return True

    async def start(self) -> None:
        pass

    async def close(self) -> None:
        pass


@pytest.mark.asyncio
async def test_health_and_document_contract() -> None:
    settings = Settings(mysql_url="sqlite+aiosqlite:///unused", mysql_readonly_url="sqlite+aiosqlite:///unused")
    app = create_app(settings, FakeContainer())
    async with app.router.lifespan_context(app):
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
            health = await client.get("/api/v1/health")
            assert health.status_code == 200
            assert health.json()["status"] == "healthy"
            indexed = await client.post("/api/v1/documents/reindex")
            assert indexed.json() == {"files": 1, "chunks": 2}
            searched = await client.post("/api/v1/documents/search", json={"query": "订单接口"})
            assert searched.json()["results"][0]["metadata"]["source"] == "orders.md"
