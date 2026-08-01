from typing import Any

import pytest

from agent.graph.workflow import AgentEngine


class FakeLlm:
    configured = True

    def __init__(self) -> None:
        self.answer_calls = 0

    async def supervisor_route(self, message: str) -> str:
        return "api_docs"

    async def generate_sql(self, message: str) -> str:
        return "SELECT name, stock_qty FROM products"

    async def answer(self, message: str, result: Any) -> str:
        self.answer_calls += 1
        return "模拟模型回答"

    async def stream_answer(self, message: str, result: Any):
        for token in ("模拟", "流式", "回答"):
            yield token


class FakeDb:
    async def execute(self, sql: str) -> dict:
        return {"sql": sql + " LIMIT 100", "columns": ["name"], "rows": [{"name": "Desk"}], "row_count": 1}


class FakeDocs:
    def search(self, query: str) -> list[dict]:
        return [{"content": "GET /api/v1/orders", "metadata": {"source": "orders.md"}, "score": 1.0}]


class FakeWeb:
    async def search(self, query: str) -> dict:
        return {"available": False, "answer": "网页搜索未启用", "results": []}


@pytest.mark.asyncio
async def test_meta_graph_path() -> None:
    engine = AgentEngine(FakeLlm(), FakeDb(), FakeDocs(), FakeWeb(), "redis://invalid")
    result = await engine.invoke("session-1", "你能做什么")
    assert result["route"] == "meta"
    assert "db_agent" not in result["trace"]["agents_used"]


@pytest.mark.asyncio
async def test_database_graph_path_and_sse_events() -> None:
    llm = FakeLlm()
    engine = AgentEngine(llm, FakeDb(), FakeDocs(), FakeWeb(), "redis://invalid")
    result = await engine.invoke("session-2", "查询库存低于 50 的商品")
    assert result["route"] == "database"
    assert "Desk" in result["final_answer"]
    assert llm.answer_calls == 0
    events = [event async for event in engine.stream_events("session-2", "查询库存低于 50 的商品")]
    assert [event["type"] for event in events] == [
        "status", "route", "tool_start", "tool_result", "reply_delta", "trace", "complete"
    ]


@pytest.mark.asyncio
async def test_non_fast_mode_streams_model_tokens() -> None:
    engine = AgentEngine(
        FakeLlm(), FakeDb(), FakeDocs(), FakeWeb(), "redis://invalid", fast_mode=False
    )
    events = [event async for event in engine.stream_events("session-3", "查询库存低于 50 的商品")]
    deltas = [event["delta"] for event in events if event["type"] == "reply_delta"]
    assert deltas == ["模拟", "流式", "回答"]


@pytest.mark.asyncio
async def test_stream_failure_after_token_does_not_report_complete() -> None:
    llm = FakeLlm()

    async def broken_stream(message: str, result: Any):
        yield "部分回答"
        raise TimeoutError("timeout")

    llm.stream_answer = broken_stream
    engine = AgentEngine(
        llm, FakeDb(), FakeDocs(), FakeWeb(), "redis://invalid", fast_mode=False
    )
    events = [event async for event in engine.stream_events("session-4", "查询库存低于 50 的商品")]
    assert [event["type"] for event in events[-2:]] == ["reply_delta", "error"]
    assert not any(event["type"] == "complete" for event in events)


def test_sse_encoding() -> None:
    payload = AgentEngine.to_sse({"type": "reply_delta", "delta": "你好"})
    assert payload.startswith("data: ")
    assert payload.endswith("\n\n")
    assert "你好" in payload
