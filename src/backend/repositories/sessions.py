from __future__ import annotations

from sqlalchemy import delete, func, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from backend.infrastructure.mysql.models import Message, Session


class SessionRepository:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    async def create(self, title: str = "新会话", user_id: str | None = None) -> Session:
        item = Session(title=title[:200] or "新会话", user_id=user_id)
        self.db.add(item)
        await self.db.commit()
        await self.db.refresh(item)
        return item

    async def list(self, user_id: str | None = None) -> list[Session]:
        query = select(Session).order_by(Session.updated_at.desc())
        if user_id is not None:
            query = query.where(Session.user_id == user_id)
        result = await self.db.execute(query)
        return list(result.scalars())

    async def get(self, session_id: str, user_id: str | None = None) -> Session | None:
        item = await self.db.get(Session, session_id)
        if item is not None and user_id is not None and item.user_id != user_id:
            return None
        return item

    async def delete(self, session_id: str, user_id: str | None = None) -> bool:
        query = delete(Session).where(Session.id == session_id)
        if user_id is not None:
            query = query.where(Session.user_id == user_id)
        result = await self.db.execute(query)
        await self.db.commit()
        return bool(result.rowcount)

    async def messages(self, session_id: str) -> list[Message]:
        result = await self.db.execute(
            select(Message)
            .where(Message.session_id == session_id)
            .order_by(Message.created_at.asc())
        )
        return list(result.scalars())

    async def recent_messages(self, session_id: str, limit: int = 20) -> list[Message]:
        result = await self.db.execute(
            select(Message)
            .where(Message.session_id == session_id)
            .order_by(Message.created_at.desc())
            .limit(limit)
        )
        return list(reversed(result.scalars().all()))

    async def add_message(
        self,
        session_id: str,
        role: str,
        content: str,
        request_id: str | None = None,
        trace: dict | None = None,
    ) -> Message:
        item = Message(
            session_id=session_id,
            role=role,
            content=content,
            request_id=request_id,
            trace=trace,
        )
        self.db.add(item)
        values: dict = {"updated_at": func.now()}
        if role == "user":
            session = await self.get(session_id)
            if session is not None and session.title == "新会话":
                values["title"] = content.strip()[:40] or "新会话"
        await self.db.execute(update(Session).where(Session.id == session_id).values(**values))
        await self.db.commit()
        await self.db.refresh(item)
        return item
