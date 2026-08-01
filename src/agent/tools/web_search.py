from typing import Any


class WebSearchTool:
    def __init__(self, api_key: str, enabled: bool) -> None:
        self.api_key = api_key
        self.enabled = enabled

    async def search(self, query: str) -> dict[str, Any]:
        if not self.enabled or not self.api_key:
            return {"available": False, "answer": "网页搜索未启用，请配置 TAVILY_API_KEY 并设置 WEB_SEARCH_ENABLED=true。", "results": []}
        from tavily import AsyncTavilyClient

        result = await AsyncTavilyClient(api_key=self.api_key).search(query=query, max_results=5)
        return {"available": True, "answer": result.get("answer", ""), "results": result.get("results", [])}
