from pathlib import Path
from types import SimpleNamespace

import pytest
from httpx import ASGITransport, AsyncClient

from backend.config.settings import Settings
from backend.infrastructure.mysql.database import Database
from backend.infrastructure.mysql.models import Base
from backend.main import create_app
from backend.repositories.users import UserRepository
from backend.runtime_controls import RuntimeControls
from backend.security import hash_password


class AuthContainer:
    def __init__(self, path: Path, settings: Settings) -> None:
        self.settings = settings
        self.database = Database(f"sqlite+aiosqlite:///{path.as_posix()}")
        self.agent = SimpleNamespace(redis_checkpoint_ready=False)
        self.docs = SimpleNamespace(ping=lambda: True, provider_ready=True)
        self.redis = None
        self.controls = RuntimeControls()

    async def start(self) -> None:
        async with self.database.engine.begin() as connection:
            await connection.run_sync(Base.metadata.create_all)
        async with self.database.session_factory() as session:
            await UserRepository(session).create("admin@example.com", hash_password("secret123"))

    async def close(self) -> None:
        await self.database.close()


@pytest.mark.asyncio
async def test_login_and_protected_sessions(tmp_path: Path) -> None:
    settings = Settings(
        _env_file=None,
        auth_enabled=True,
        jwt_secret="test-secret",
        rate_limit_enabled=False,
        mysql_url="sqlite+aiosqlite:///unused",
        mysql_readonly_url="sqlite+aiosqlite:///unused",
    )
    app = create_app(settings, AuthContainer(tmp_path / "auth.db", settings))
    async with app.router.lifespan_context(app):
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
            assert (await client.get("/api/v1/sessions")).status_code == 401
            login = await client.post("/api/v1/auth/login", json={"email": "admin@example.com", "password": "secret123"})
            assert login.status_code == 200
            token = login.json()["access_token"]
            headers = {"Authorization": f"Bearer {token}"}
            created = await client.post("/api/v1/sessions", json={}, headers=headers)
            assert created.status_code == 201
            listed = await client.get("/api/v1/sessions", headers=headers)
            assert [item["id"] for item in listed.json()] == [created.json()["id"]]
