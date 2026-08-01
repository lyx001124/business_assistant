import json
import re
from collections.abc import AsyncIterator
from typing import Any

from langchain_openai import ChatOpenAI

from agent.prompts.templates import ANSWER_PROMPT, SQL_PROMPT, SUPERVISOR_PROMPT


class DeepSeekNotConfigured(RuntimeError):
    pass


class DeepSeekClient:
    def __init__(
        self,
        api_key: str,
        base_url: str,
        model: str,
        temperature: float = 0,
        chat_model: Any | None = None,
        timeout: int = 20,
        max_retries: int = 1,
    ) -> None:
        self.configured = bool(api_key) or chat_model is not None
        self.model = chat_model
        if chat_model is None and api_key:
            self.model = ChatOpenAI(
                api_key=api_key,
                base_url=base_url,
                model=model,
                temperature=temperature,
                timeout=timeout,
                max_retries=max_retries,
            )

    async def _ask(self, prompt: str) -> str:
        if self.model is None:
            raise DeepSeekNotConfigured("DeepSeek 未配置，请设置 DEEPSEEK_API_KEY")
        response = await self.model.ainvoke(prompt)
        content = getattr(response, "content", response)
        if isinstance(content, list):
            content = "".join(str(item.get("text", item)) if isinstance(item, dict) else str(item) for item in content)
        return str(content).strip()

    async def supervisor_route(self, message: str) -> str:
        raw = await self._ask(SUPERVISOR_PROMPT.format(message=message))
        try:
            payload = json.loads(re.search(r"\{.*\}", raw, re.S).group(0))
            route = str(payload.get("route", "web"))
        except (AttributeError, json.JSONDecodeError):
            route = raw.lower().strip()
        return route if route in {"database", "api_docs", "web", "diagram"} else "web"

    async def generate_sql(self, message: str) -> str:
        raw = await self._ask(SQL_PROMPT.format(message=message))
        fenced = re.search(r"```(?:sql)?\s*(.*?)```", raw, re.I | re.S)
        return (fenced.group(1) if fenced else raw).strip()

    async def answer(self, message: str, tool_result: Any) -> str:
        return await self._ask(
            ANSWER_PROMPT.format(message=message, tool_result=json.dumps(tool_result, ensure_ascii=False, default=str))
        )

    async def stream_answer(self, message: str, tool_result: Any) -> AsyncIterator[str]:
        if self.model is None:
            raise DeepSeekNotConfigured("DeepSeek 未配置，请设置 DEEPSEEK_API_KEY")
        prompt = ANSWER_PROMPT.format(
            message=message,
            tool_result=json.dumps(tool_result, ensure_ascii=False, default=str),
        )
        async for chunk in self.model.astream(prompt):
            content = getattr(chunk, "content", chunk)
            if isinstance(content, list):
                content = "".join(
                    str(item.get("text", "")) if isinstance(item, dict) else str(item)
                    for item in content
                )
            if content:
                yield str(content)
