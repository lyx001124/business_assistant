import asyncio
import time
from collections import defaultdict, deque
from typing import Any


class RuntimeControls:
    def __init__(self, redis_client: Any = None) -> None:
        self.redis = redis_client
        self._windows: dict[str, deque[float]] = defaultdict(deque)
        self._lock = asyncio.Lock()

    @property
    def distributed(self) -> bool:
        return self.redis is not None

    async def allow(self, key: str, limit: int, window_seconds: int = 60) -> tuple[bool, int]:
        now = int(time.time())
        if self.redis is not None:
            bucket = f"rate:{key}:{now // window_seconds}"
            try:
                count = await self.redis.incr(bucket)
                if count == 1:
                    await self.redis.expire(bucket, window_seconds + 1)
                return count <= limit, max(0, limit - count)
            except Exception:
                self.redis = None
        async with self._lock:
            entries = self._windows[key]
            cutoff = time.monotonic() - window_seconds
            while entries and entries[0] < cutoff:
                entries.popleft()
            if len(entries) >= limit:
                return False, 0
            entries.append(time.monotonic())
            return True, limit - len(entries)
