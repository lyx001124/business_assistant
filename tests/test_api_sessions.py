from pathlib import Path
from types import SimpleNamespace

import pytest
from httpx import ASGITransport, AsyncClient

from backend.config.settings import Settings
from backend.infrastructure.mysql.database import Database
from backend.infrastructure.mysql.models import Base
from backend.main import create_app


class FakeAgent:
    redis_checkpoint_ready = True

    async def invoke(self, session_id: str, message: str, history: list[dict]) -> dict:
        return {
            "route": "meta",
            "final_answer": "模拟业务助手回答",
            "trace": {"route": "meta", "agents_used": ["meta_agent"], "steps": []},
            "error": None,
        }

    async def stream_events(self, session_id: str, message: str, history: list[dict]):
        yield {"type": "status", "status": "started"}
        yield {"type": "route", "route": "meta"}
        yield {"type": "reply_delta", "delta": "流式回答"}
        yield {"type": "trace", "trace": {"route": "meta"}}
        yield {"type": "complete", "success": True}

    @staticmethod
    def to_sse(event: dict) -> str:
        import json

        return f"data: {json.dumps(event, ensure_ascii=False)}\n\n"


class SqliteContainer:
    def __init__(self, path: Path) -> None:
        self.database = Database(f"sqlite+aiosqlite:///{path.as_posix()}")
        self.agent = FakeAgent()
        self.settings = SimpleNamespace(deepseek_configured=True)
        self.redis = SimpleNamespace(ping=self._true)
        self.docs = SimpleNamespace(ping=lambda: True)

    async def _true(self) -> bool:
        return True

    async def start(self) -> None:
        async with self.database.engine.begin() as connection:
            await connection.run_sync(Base.metadata.create_all)

    async def close(self) -> None:
        await self.database.close()


@pytest.mark.asyncio
async def test_session_chat_history_and_stream(tmp_path: Path) -> None:
    settings = Settings(mysql_url="sqlite+aiosqlite:///unused", mysql_readonly_url="sqlite+aiosqlite:///unused")
    app = create_app(settings, SqliteContainer(tmp_path / "api.db"))
    async with app.router.lifespan_context(app):
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
            created = await client.post("/api/v1/sessions", json={"title": "测试会话"})
            assert created.status_code == 201
            session_id = created.json()["id"]

            reply = await client.post(
                f"/api/v1/sessions/{session_id}/chat", json={"message": "你能做什么"}
            )
            assert reply.status_code == 200
            assert reply.json()["reply"] == "模拟业务助手回答"

            history = await client.get(f"/api/v1/sessions/{session_id}/messages")
            assert [item["role"] for item in history.json()] == ["user", "assistant"]
            session = await client.get(f"/api/v1/sessions/{session_id}")
            assert session.json()["title"] == "测试会话"

            stream = await client.post(
                f"/api/v1/sessions/{session_id}/chat/stream", json={"message": "继续"}
            )
            assert stream.status_code == 200
            assert '"type": "reply_delta"' in stream.text
            assert "流式回答" in stream.text

            deleted = await client.delete(f"/api/v1/sessions/{session_id}")
            assert deleted.status_code == 204


@pytest.mark.asyncio
async def test_default_session_title_uses_first_question(tmp_path: Path) -> None:
    settings = Settings(mysql_url="sqlite+aiosqlite:///unused", mysql_readonly_url="sqlite+aiosqlite:///unused")
    app = create_app(settings, SqliteContainer(tmp_path / "title.db"))
    async with app.router.lifespan_context(app):
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
            created = await client.post("/api/v1/sessions", json={})
            session_id = created.json()["id"]
            await client.post(
                f"/api/v1/sessions/{session_id}/chat",
                json={"message": "分析本月库存风险并给出补货建议"},
            )
            session = await client.get(f"/api/v1/sessions/{session_id}")
            assert session.json()["title"] == "分析本月库存风险并给出补货建议"
