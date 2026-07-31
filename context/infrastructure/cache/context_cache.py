"""
In-Memory Context Cache (implements CacheProvider).
"""

import time
from typing import Optional, Dict, Any
from .cache_provider import CacheProvider
from ...manager.context_snapshot import ContextSnapshot


class ContextCache(CacheProvider[ContextSnapshot]):
    def __init__(self, default_ttl_seconds: int = 300):
        self._cache: Dict[str, tuple[float, ContextSnapshot]] = {}
        self._default_ttl = default_ttl_seconds

    def get(self, key: str) -> Optional[ContextSnapshot]:
        entry = self._cache.get(key)
        if entry:
            timestamp, snapshot = entry
            if time.monotonic() - timestamp < self._default_ttl:
                return snapshot
            else:
                del self._cache[key]
        return None

    def set(self, key: str, value: ContextSnapshot, ttl_seconds: Optional[int] = None) -> None:
        ttl = ttl_seconds if ttl_seconds is not None else self._default_ttl
        self._cache[key] = (time.monotonic(), value)

    def invalidate(self, key: str) -> None:
        self._cache.pop(key, None)

    def clear(self) -> None:
        self._cache.clear()
