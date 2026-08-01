"""Run read-only service checks without starting Docker."""
import asyncio
import json

from backend.config.settings import get_settings
from backend.container import Container


async def main() -> None:
    container = Container(get_settings())
    try:
        await container.start()
        result = {
            "mysql": await container.database.ping(),
            "redis": bool(container.redis and await container.redis.ping()),
            "redis_checkpoint": container.agent.redis_checkpoint_ready,
            "chroma": container.docs.ping(),
            "embedding": container.docs.provider_ready,
            "deepseek_configured": container.settings.deepseek_configured,
            "tavily_configured": bool(container.settings.tavily_api_key),
        }
        print(json.dumps(result, ensure_ascii=False, indent=2))
    finally:
        await container.close()


if __name__ == "__main__":
    asyncio.run(main())
