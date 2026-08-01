from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.ext.asyncio import AsyncSession

from backend.api.deps import enforce_rate_limit, get_container, get_current_user, get_db, get_request_id
from backend.container import Container
from backend.repositories.sessions import SessionRepository
from backend.schemas.chat import ChatRequest, ChatResponse
from backend.services.chat import ChatService, SessionNotFoundError
from backend.infrastructure.mysql.models import User


router = APIRouter(tags=["chat"])


@router.post("/sessions/{session_id}/chat", response_model=ChatResponse)
async def chat(
    session_id: str,
    body: ChatRequest,
    db: AsyncSession = Depends(get_db),
    container: Container = Depends(get_container),
    request_id: str = Depends(get_request_id),
    _: None = Depends(enforce_rate_limit),
    user: User | None = Depends(get_current_user),
) -> ChatResponse:
    try:
        if await SessionRepository(db).get(session_id, user.id if user else None) is None:
            raise SessionNotFoundError(session_id)
        return await ChatService(db, container.agent).chat(session_id, body.message, request_id)
    except SessionNotFoundError:
        raise HTTPException(404, "会话不存在") from None


@router.post("/sessions/{session_id}/chat/stream")
async def chat_stream(
    session_id: str,
    body: ChatRequest,
    db: AsyncSession = Depends(get_db),
    container: Container = Depends(get_container),
    request_id: str = Depends(get_request_id),
    _: None = Depends(enforce_rate_limit),
    user: User | None = Depends(get_current_user),
) -> StreamingResponse:
    if await SessionRepository(db).get(session_id, user.id if user else None) is None:
        raise HTTPException(404, "会话不存在")
    service = ChatService(db, container.agent)
    return StreamingResponse(
        service.stream(session_id, body.message, request_id),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no", "X-Request-Id": request_id},
    )


@router.post("/chat", response_model=ChatResponse)
async def legacy_chat(
    body: ChatRequest,
    db: AsyncSession = Depends(get_db),
    container: Container = Depends(get_container),
    request_id: str = Depends(get_request_id),
    _: None = Depends(enforce_rate_limit),
    user: User | None = Depends(get_current_user),
) -> ChatResponse:
    session = await SessionRepository(db).create(body.message[:40], user.id if user else None)
    return await ChatService(db, container.agent).chat(session.id, body.message, request_id)
