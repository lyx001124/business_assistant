import json
from collections.abc import AsyncIterator
from typing import Any, TypedDict

from langgraph.graph import END, START, StateGraph

from agent.nodes.llm import DeepSeekClient, DeepSeekNotConfigured
from agent.routing.classifier import Route, classify_route
from agent.tools.chroma_docs import ChromaDocumentStore
from agent.tools.diagram import generate_relationship_dot
from agent.tools.mysql_query import MySQLQueryTool
from agent.tools.web_search import WebSearchTool


class AgentState(TypedDict, total=False):
    session_id: str
    user_message: str
    route: str | None
    messages: list[dict[str, str]]
    sql: str | None
    tool_result: dict[str, Any] | None
    retrieved_docs: list[dict[str, Any]]
    trace: dict[str, Any]
    final_answer: str | None
    error: str | None
    stream_response: bool
    needs_llm_answer: bool


SQL_TEMPLATES: list[tuple[tuple[str, ...], str]] = [
    (("数据库有哪些表", "有哪些表"), "SELECT TABLE_NAME AS table_name FROM information_schema.TABLES WHERE TABLE_SCHEMA = DATABASE() AND TABLE_NAME IN ('categories','suppliers','products','product_suppliers','customers','orders','order_items','payments','inventory_movements')"),
    (("库存低于",), "SELECT id, sku, name, stock_qty FROM products WHERE stock_qty < 50 ORDER BY stock_qty"),
    (("每个客户", "订单数量"), "SELECT c.id, c.name, COUNT(o.id) AS order_count FROM customers c LEFT JOIN orders o ON o.customer_id = c.id GROUP BY c.id, c.name ORDER BY order_count DESC"),
    (("销量最高",), "SELECT p.id, p.name, SUM(oi.quantity) AS sales_qty FROM products p JOIN order_items oi ON oi.product_id = p.id GROUP BY p.id, p.name ORDER BY sales_qty DESC LIMIT 5"),
]


def deterministic_sql(message: str) -> str | None:
    for terms, sql in SQL_TEMPLATES:
        if all(term in message for term in terms):
            return sql
    return None


class AgentEngine:
    def __init__(
        self,
        llm: DeepSeekClient,
        db_tool: MySQLQueryTool,
        docs: ChromaDocumentStore,
        web: WebSearchTool,
        redis_url: str,
        *,
        fast_mode: bool = True,
    ) -> None:
        self.llm = llm
        self.db_tool = db_tool
        self.docs = docs
        self.web = web
        self.redis_url = redis_url
        self.fast_mode = fast_mode
        self._checkpointer_context: Any = None
        self._checkpointer: Any = None
        self.graph = self._build().compile()

    def _build(self) -> StateGraph:
        graph = StateGraph(AgentState)
        graph.add_node("route", self._route)
        graph.add_node("meta", self._meta)
        graph.add_node("api_docs", self._api_docs)
        graph.add_node("database", self._database)
        graph.add_node("web", self._web)
        graph.add_node("diagram", self._diagram)
        graph.add_node("supervisor", self._supervisor)
        graph.add_edge(START, "route")
        graph.add_conditional_edges(
            "route",
            lambda state: state["route"],
            {route.value: route.value for route in Route},
        )
        graph.add_conditional_edges(
            "supervisor",
            lambda state: state["route"],
            {route.value: route.value for route in (Route.DATABASE, Route.API_DOCS, Route.WEB, Route.DIAGRAM)},
        )
        for node in ("meta", "api_docs", "database", "web", "diagram"):
            graph.add_edge(node, END)
        return graph

    async def start(self) -> None:
        try:
            from langgraph.checkpoint.redis.aio import AsyncRedisSaver

            self._checkpointer_context = AsyncRedisSaver.from_conn_string(self.redis_url)
            self._checkpointer = await self._checkpointer_context.__aenter__()
            await self._checkpointer.asetup()
            self.graph = self._build().compile(checkpointer=self._checkpointer)
        except Exception:
            self._checkpointer_context = None
            self._checkpointer = None
            self.graph = self._build().compile()

    async def close(self) -> None:
        if self._checkpointer_context is not None:
            await self._checkpointer_context.__aexit__(None, None, None)

    @property
    def redis_checkpoint_ready(self) -> bool:
        return self._checkpointer is not None

    async def _route(self, state: AgentState) -> AgentState:
        route = classify_route(state["user_message"])
        trace = {"route": route.value, "agents_used": [], "steps": [{"type": "route", "title": "请求已分类", "detail": route.value}]}
        return {"route": route.value, "trace": trace}

    async def _supervisor(self, state: AgentState) -> AgentState:
        try:
            route = await self.llm.supervisor_route(state["user_message"])
        except Exception:
            route = Route.WEB.value
        trace = state["trace"]
        trace["route"] = route
        trace["steps"].append({"type": "delegate", "title": "Supervisor 已选择能力", "detail": route})
        return {"route": route, "trace": trace}

    async def _meta(self, state: AgentState) -> AgentState:
        answer = "我可以查询订单、客户、商品、库存和支付数据，检索 API 文档，搜索公开网页信息，并生成业务表关系图。"
        return self._finish(state, answer, "meta_agent")

    async def _api_docs(self, state: AgentState) -> AgentState:
        docs = self.docs.search(state["user_message"])
        if not docs:
            answer = "API 文档索引为空，请先调用 POST /api/v1/documents/reindex 建立索引。"
        else:
            evidence = "\n\n".join(f"来源：{item['metadata'].get('source')}\n{item['content']}" for item in docs[:3])
            answer = evidence
            if not self.fast_mode and not state.get("stream_response"):
                try:
                    answer = await self.llm.answer(state["user_message"], docs[:3])
                except Exception:
                    pass
        result = self._finish(state, answer, "api_docs_agent")
        result["retrieved_docs"] = docs
        result["tool_result"] = {"documents": docs}
        result["needs_llm_answer"] = bool(docs) and not self.fast_mode and state.get("stream_response", False)
        return result

    async def _database(self, state: AgentState) -> AgentState:
        sql = deterministic_sql(state["user_message"])
        if sql is None:
            try:
                sql = await self.llm.generate_sql(state["user_message"])
            except DeepSeekNotConfigured as exc:
                return self._error(state, str(exc), "db_agent")
        try:
            result = await self.db_tool.execute(sql)
            answer = self._format_rows(result)
            if not self.fast_mode and not state.get("stream_response"):
                try:
                    answer = await self.llm.answer(state["user_message"], result)
                except Exception:
                    pass
            output = self._finish(state, answer, "db_agent")
            output.update(
                {
                    "sql": result["sql"],
                    "tool_result": result,
                    "needs_llm_answer": not self.fast_mode and state.get("stream_response", False),
                }
            )
            return output
        except Exception as exc:
            return self._error(state, f"业务查询失败：{exc}", "db_agent")

    async def _web(self, state: AgentState) -> AgentState:
        result = await self.web.search(state["user_message"])
        answer = result.get("answer") or "\n".join(item.get("content", "") for item in result.get("results", [])[:3])
        output = self._finish(state, answer, "web_agent")
        output["tool_result"] = result
        return output

    async def _diagram(self, state: AgentState) -> AgentState:
        dot = generate_relationship_dot(state["user_message"])
        answer = f"已生成 Graphviz DOT：\n```dot\n{dot}\n```"
        output = self._finish(state, answer, "diagram_agent")
        output["tool_result"] = {"format": "dot", "content": dot}
        return output

    def _finish(self, state: AgentState, answer: str, agent: str) -> AgentState:
        trace = state["trace"]
        trace["agents_used"].append(agent)
        trace["steps"].append({"type": "complete", "title": "处理完成", "agent": agent})
        return {"final_answer": answer, "trace": trace, "error": None}

    def _error(self, state: AgentState, error: str, agent: str) -> AgentState:
        trace = state["trace"]
        trace["agents_used"].append(agent)
        trace["steps"].append({"type": "error", "title": "处理失败", "detail": error, "agent": agent})
        return {"final_answer": error, "trace": trace, "error": error}

    @staticmethod
    def _format_rows(result: dict[str, Any]) -> str:
        rows = result.get("rows", [])
        if not rows:
            return "查询成功，但没有符合条件的数据。"
        columns = list(rows[0])
        header = "| " + " | ".join(columns) + " |"
        separator = "| " + " | ".join("---" for _ in columns) + " |"
        body = ["| " + " | ".join(str(row.get(col, "")) for col in columns) + " |" for row in rows]
        return "\n".join([header, separator, *body])

    async def invoke(self, session_id: str, message: str, history: list[dict[str, str]] | None = None, *, stream_response: bool = False) -> AgentState:
        initial: AgentState = {"session_id": session_id, "user_message": message, "messages": history or [], "route": None, "trace": {}, "retrieved_docs": [], "stream_response": stream_response}
        return await self.graph.ainvoke(initial, config={"configurable": {"thread_id": session_id}})

    async def stream_events(self, session_id: str, message: str, history: list[dict[str, str]] | None = None) -> AsyncIterator[dict[str, Any]]:
        yield {"type": "status", "status": "started"}
        try:
            result = await self.invoke(session_id, message, history, stream_response=True)
        except Exception as exc:
            yield {"type": "error", "error": f"Agent 执行失败：{exc}"}
            return
        yield {"type": "route", "route": result.get("route")}
        if result.get("tool_result") is not None:
            tool = {
                "database": "mysql_query",
                "api_docs": "chroma_search",
                "web": "web_search",
                "diagram": "graphviz_dot",
            }.get(result.get("route"), "agent_tool")
            yield {"type": "tool_start", "tool": tool}
            yield {"type": "tool_result", "result": result["tool_result"]}
        if result.get("error"):
            yield {"type": "error", "error": result["error"]}
            return
        if result.get("needs_llm_answer"):
            emitted = False
            try:
                async for delta in self.llm.stream_answer(message, result.get("tool_result")):
                    emitted = True
                    yield {"type": "reply_delta", "delta": delta}
            except Exception as exc:
                if not emitted:
                    yield {"type": "reply_delta", "delta": result.get("final_answer") or ""}
                else:
                    yield {"type": "error", "error": f"模型流式输出中断：{exc}"}
                    return
        else:
            answer = result.get("final_answer") or ""
            if answer:
                yield {"type": "reply_delta", "delta": answer}
        yield {"type": "trace", "trace": result.get("trace", {})}
        yield {"type": "complete", "success": True}

    @staticmethod
    def to_sse(event: dict[str, Any]) -> str:
        return f"data: {json.dumps(event, ensure_ascii=False, default=str)}\n\n"
