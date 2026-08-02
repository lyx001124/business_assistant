from typing import Any

from agent.graph.workflow import AgentEngine
from agent.nodes.llm import DeepSeekClient
from agent.tools.chroma_docs import ChromaDocumentStore
from agent.tools.mysql_query import MySQLQueryTool
from agent.tools.web_search import WebSearchTool
from backend.config.settings import Settings
from backend.infrastructure.mysql.database import Database
from backend.runtime_controls import RuntimeControls


class Container:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.database = Database(settings.mysql_url, echo=settings.debug)
        self.query_tool = MySQLQueryTool(
            settings.mysql_readonly_url,
            max_rows=settings.sql_max_rows,
            timeout=settings.sql_timeout_seconds,
        )
        self.docs = ChromaDocumentStore(
            settings.chroma_path,
            settings.api_docs_path,
            settings.embedding_provider,
            settings.embedding_model,
            settings.embedding_api_key,
            settings.embedding_base_url,
            candidate_limit=settings.chroma_candidate_limit,
            retrieval_mode=settings.chroma_retrieval_mode,
        )
        self.llm = DeepSeekClient(
            settings.deepseek_api_key,
            settings.deepseek_base_url,
            settings.deepseek_model,
            settings.deepseek_temperature,
            timeout=settings.deepseek_timeout_seconds,
            max_retries=settings.deepseek_max_retries,
        )
        self.web = WebSearchTool(settings.tavily_api_key, settings.web_search_enabled)
        self.agent = AgentEngine(
            self.llm,
            self.query_tool,
            self.docs,
            self.web,
            settings.redis_url,
            fast_mode=settings.fast_mode,
        )
        self.redis: Any = None
        self.controls = RuntimeControls()

    async def start(self) -> None:
        if self.settings.auth_enabled and not self.settings.auth_safe:
            raise RuntimeError("AUTH_ENABLED=true 时必须修改 JWT_SECRET")
        try:
            from redis.asyncio import from_url

            self.redis = from_url(self.settings.redis_url, decode_responses=True)
            await self.redis.ping()
            self.query_tool.set_cache(self.redis)
            self.controls = RuntimeControls(self.redis)
        except Exception:
            self.redis = None
        await self.agent.start()

    async def close(self) -> None:
        await self.agent.close()
        await self.query_tool.close()
        await self.database.close()
        if self.redis is not None:
            await self.redis.aclose()
