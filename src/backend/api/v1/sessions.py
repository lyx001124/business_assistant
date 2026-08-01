from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.ext.asyncio import AsyncSession

from backend.api.deps import get_current_user, get_db
from backend.infrastructure.mysql.models import User
from backend.repositories.sessions import SessionRepository
from backend.schemas.sessions import MessageOut, SessionCreate, SessionOut


router = APIRouter(prefix="/sessions", tags=["sessions"])


@router.post("", response_model=SessionOut, status_code=status.HTTP_201_CREATED)
async def create_session(body: SessionCreate, db: AsyncSession = Depends(get_db), user: User | None = Depends(get_current_user)) -> SessionOut:
    return SessionOut.model_validate(await SessionRepository(db).create(body.title, user.id if user else None))


@router.get("", response_model=list[SessionOut])
async def list_sessions(db: AsyncSession = Depends(get_db), user: User | None = Depends(get_current_user)) -> list[SessionOut]:
    return [SessionOut.model_validate(item) for item in await SessionRepository(db).list(user.id if user else None)]


@router.get("/{session_id}", response_model=SessionOut)
async def get_session(session_id: str, db: AsyncSession = Depends(get_db), user: User | None = Depends(get_current_user)) -> SessionOut:
    item = await SessionRepository(db).get(session_id, user.id if user else None)
    if item is None:
        raise HTTPException(404, "会话不存在")
    return SessionOut.model_validate(item)


@router.get("/{session_id}/messages", response_model=list[MessageOut])
async def get_messages(session_id: str, db: AsyncSession = Depends(get_db), user: User | None = Depends(get_current_user)) -> list[MessageOut]:
    repo = SessionRepository(db)
    if await repo.get(session_id, user.id if user else None) is None:
        raise HTTPException(404, "会话不存在")
    return [MessageOut.model_validate(item) for item in await repo.messages(session_id)]


@router.delete("/{session_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_session(session_id: str, db: AsyncSession = Depends(get_db), user: User | None = Depends(get_current_user)) -> Response:
    if not await SessionRepository(db).delete(session_id, user.id if user else None):
        raise HTTPException(404, "会话不存在")
    return Response(status_code=status.HTTP_204_NO_CONTENT)
