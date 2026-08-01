from typing import Any

from pydantic import BaseModel, Field, field_validator


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)

    @field_validator("message")
    @classmethod
    def reject_blank(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("消息不能为空")
        return value


class ChatResponse(BaseModel):
    reply: str
    success: bool = True
    error: str | None = None
    error_type: str | None = None
    request_id: str
    trace: dict[str, Any]
    session_id: str
    sql: str | None = None
    tool_result: dict[str, Any] | None = None

