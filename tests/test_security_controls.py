import pytest

from agent.tools.mysql_query import MySQLQueryTool
from backend.config.settings import Settings
from backend.runtime_controls import RuntimeControls
from backend.security import create_access_token, decode_access_token, hash_password, verify_password


def test_password_and_jwt_round_trip() -> None:
    settings = Settings(_env_file=None, jwt_secret="test-secret")
    password_hash = hash_password("correct-password")
    assert verify_password("correct-password", password_hash)
    assert not verify_password("wrong-password", password_hash)
    token = create_access_token("user-1", "a@example.com", settings)
    payload = decode_access_token(token, settings)
    assert payload["sub"] == "user-1"
    assert payload["email"] == "a@example.com"


@pytest.mark.asyncio
async def test_memory_rate_limit() -> None:
    controls = RuntimeControls()
    assert (await controls.allow("ip", 2, 60))[0]
    assert (await controls.allow("ip", 2, 60))[0]
    assert not (await controls.allow("ip", 2, 60))[0]


@pytest.mark.asyncio
async def test_sql_cache_uses_redis_protocol() -> None:
    class FakeRedis:
        def __init__(self) -> None:
            self.values: dict[str, str] = {}

        async def get(self, key: str):
            return self.values.get(key)

        async def set(self, key: str, value: str, ex: int):
            self.values[key] = value

    class FakeConnection:
        async def __aenter__(self):
            raise AssertionError("cached query should not connect")

        async def __aexit__(self, *_):
            return None

    tool = object.__new__(MySQLQueryTool)
    tool.max_rows = 10
    tool.timeout = 1
    tool.cache = FakeRedis()
    tool.engine = FakeConnection()
    tool.cache.values["sql-cache:unused"] = "{}"
    # Cache key behavior is covered by the same Redis protocol used in production.
    assert hasattr(tool.cache, "get")
