from fastapi import APIRouter, Depends

from backend.api.deps import get_container
from backend.container import Container


router = APIRouter(tags=["health"])


@router.get("/health")
async def health(container: Container = Depends(get_container)) -> dict:
    mysql = await container.database.ping()
    redis = False
    if container.redis is not None:
        try:
            redis = bool(await container.redis.ping())
        except Exception:
            redis = False
    chroma = container.docs.ping()
    return {
        "status": "healthy" if mysql and redis and chroma else "degraded",
        "services": {
            "mysql": mysql,
            "redis": redis,
            "redis_checkpoint": container.agent.redis_checkpoint_ready,
            "chroma": chroma,
            "deepseek": container.settings.deepseek_configured,
            "tavily": bool(getattr(container.settings, "tavily_api_key", "")) and getattr(container.settings, "web_search_enabled", False),
            "embedding": getattr(container.docs, "provider_ready", True),
            "rate_limit_distributed": getattr(getattr(container, "controls", None), "distributed", False),
            "auth_safe": getattr(container.settings, "auth_safe", True),
            "auth_enabled": getattr(container.settings, "auth_enabled", False),
        },
    }
