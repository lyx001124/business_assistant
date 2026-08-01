from collections.abc import AsyncIterator
from uuid import uuid4

from sqlalchemy.ext.asyncio import AsyncSession

from agent.graph.workflow import AgentEngine
from backend.repositories.sessions import SessionRepository
from backend.schemas.chat import ChatResponse


class SessionNotFoundError(LookupError):
    pass


class ChatService:
    def __init__(self, db: AsyncSession, engine: AgentEngine) -> None:
        self.repo = SessionRepository(db)
        self.engine = engine

    async def chat(self, session_id: str, message: str, request_id: str | None = None) -> ChatResponse:
        request_id = request_id or f"req_{uuid4().hex}"
        previous = await self.repo.recent_messages(session_id)
        await self.repo.add_message(session_id, "user", message, request_id)
        history = [{"role": item.role, "content": item.content} for item in previous]
        result = await self.engine.invoke(session_id, message, history)
        reply = result.get("final_answer") or "未生成回复"
        trace = result.get("trace", {})
        await self.repo.add_message(session_id, "assistant", reply, request_id, trace)
        return ChatResponse(
            reply=reply,
            success=not bool(result.get("error")),
            error=result.get("error"),
            error_type="agent_error" if result.get("error") else None,
            request_id=request_id,
            trace=trace,
            session_id=session_id,
            sql=result.get("sql"),
            tool_result=result.get("tool_result"),
        )

    async def stream(self, session_id: str, message: str, request_id: str | None = None) -> AsyncIterator[str]:
        request_id = request_id or f"req_{uuid4().hex}"
        # Flush an SSE frame before history persistence and agent execution.
        yield self.engine.to_sse(
            {"type": "status", "status": "started", "request_id": request_id}
        )
        previous = await self.repo.recent_messages(session_id)
        await self.repo.add_message(session_id, "user", message, request_id)
        history = [{"role": item.role, "content": item.content} for item in previous]
        reply_parts: list[str] = []
        final_trace: dict = {}
        had_error = False
        async for event in self.engine.stream_events(session_id, message, history):
            if event["type"] == "status" and event.get("status") == "started":
                continue
            event["request_id"] = request_id
            if event["type"] == "reply_delta":
                reply_parts.append(event["delta"])
            elif event["type"] == "trace":
                final_trace = event["trace"]
            elif event["type"] == "error":
                had_error = True
                reply_parts.append(event["error"])
            yield self.engine.to_sse(event)
        reply = "".join(reply_parts) or ("处理失败" if had_error else "未生成回复")
        await self.repo.add_message(session_id, "assistant", reply, request_id, final_trace)
