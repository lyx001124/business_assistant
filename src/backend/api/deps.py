from collections.abc import AsyncIterator
from uuid import uuid4

from fastapi import Depends, HTTPException, Request, status
from sqlalchemy.ext.asyncio import AsyncSession

from backend.container import Container
from backend.config.settings import Settings
from backend.infrastructure.mysql.models import User
from backend.security import decode_access_token


def get_container(request: Request) -> Container:
    return request.app.state.container


def get_settings_dep(container: Container = Depends(get_container)) -> Settings:
    return container.settings


async def enforce_rate_limit(request: Request, container: Container = Depends(get_container)) -> None:
    if not getattr(container.settings, "rate_limit_enabled", False):
        return
    key = request.headers.get("X-Forwarded-For", request.client.host if request.client else "unknown").split(",")[0].strip()
    allowed, _ = await container.controls.allow(key, getattr(container.settings, "rate_limit_per_minute", 60))
    if not allowed:
        raise HTTPException(status_code=status.HTTP_429_TOO_MANY_REQUESTS, detail="请求过于频繁，请稍后再试")


async def get_db(container: Container = Depends(get_container)) -> AsyncIterator[AsyncSession | None]:
    session_factory = getattr(container.database, "session_factory", None)
    if session_factory is None:
        yield None
        return
    async with session_factory() as session:
        yield session


async def get_current_user(
    request: Request,
    db: AsyncSession | None = Depends(get_db),
    container: Container = Depends(get_container),
) -> User | None:
    if not getattr(container.settings, "auth_enabled", False):
        return None
    authorization = request.headers.get("Authorization", "")
    if not authorization.lower().startswith("bearer "):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="需要登录")
    try:
        payload = decode_access_token(authorization[7:].strip(), container.settings)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(exc)) from exc
    if db is None:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="用户服务不可用")
    user = await db.get(User, payload.get("sub"))
    if user is None or not user.is_active:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="用户不存在或已停用")
    return user


def get_request_id(request: Request) -> str:
    return request.headers.get("X-Request-Id") or f"req_{uuid4().hex}"
