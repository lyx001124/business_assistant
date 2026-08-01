from typing import Any

import pytest

from agent.graph.workflow import AgentEngine, deterministic_sql


class FakeLlm:
    configured = True

    def __init__(self) -> None:
        self.answer_calls = 0
        self.sql_calls = 0

    async def supervisor_route(self, message: str) -> str:
        return "api_docs"

    async def generate_sql(self, message: str) -> str:
        self.sql_calls += 1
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


@pytest.mark.parametrize(
    ("message", "expected"),
    [
        ("查询库存低于 80 的商品", "stock_qty < 80"),
        ("列出最近 5 条订单", "LIMIT 5"),
        ("查询销量最高的 8 个商品", "LIMIT 8"),
        ("查询商品列表", "FROM products p"),
        ("统计订单状态分布", "GROUP BY status"),
        ("统计支付方式金额", "GROUP BY pay_method"),
        ("统计总销售额", "total_sales"),
    ],
)
def test_common_business_queries_use_local_sql(message: str, expected: str) -> None:
    sql = deterministic_sql(message)
    assert sql is not None
    assert expected in sql


@pytest.mark.asyncio
async def test_common_database_query_skips_sql_model() -> None:
    llm = FakeLlm()
    engine = AgentEngine(llm, FakeDb(), FakeDocs(), FakeWeb(), "redis://invalid")
    await engine.invoke("session-5", "列出最近 5 条订单")
    assert llm.sql_calls == 0


COMPLEX_CUSTOMER_ANALYSIS = (
    "请统计每位客户的订单总数、已完成订单数、已支付金额和购买商品总数量，"
    "只保留至少有一笔订单的客户，并按照已支付金额从高到低排序；"
    "结果中显示客户姓名、会员等级、所在城市，如果已支付金额相同则按照订单总数降序排列。"
)


def test_multi_metric_query_does_not_match_simple_count_template() -> None:
    assert deterministic_sql(COMPLEX_CUSTOMER_ANALYSIS) is None


@pytest.mark.asyncio
async def test_multi_metric_query_uses_sql_model() -> None:
    llm = FakeLlm()
    engine = AgentEngine(llm, FakeDb(), FakeDocs(), FakeWeb(), "redis://invalid")
    await engine.invoke("session-6", COMPLEX_CUSTOMER_ANALYSIS)
    assert llm.sql_calls == 1
