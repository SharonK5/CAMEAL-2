import time
from typing import Sequence
from context.governance import GovernanceContext
from .context_provider import ContextProvider

class CachedContextProvider(ContextProvider):
    def __init__(self, provider: ContextProvider, ttl_seconds: int = 60):
        self._provider = provider
        self._ttl = ttl_seconds
        self._cache = {}
        self._all_cached = None
        self._all_identifiers_cached = None

    def _is_expired(self, timestamp: float) -> bool:
        return time.monotonic() - timestamp > self._ttl

    def get(self, identifier: str) -> GovernanceContext | None:
        now = time.monotonic()
        cached = self._cache.get(identifier)
        if cached and not self._is_expired(cached[0]):
            return cached[1]
        ctx = self._provider.get(identifier)
        if ctx is not None:
            self._cache[identifier] = (now, ctx)
        return ctx

    def list_identifiers(self):
        now = time.monotonic()
        if self._all_identifiers_cached and not self._is_expired(self._all_identifiers_cached[0]):
            return self._all_identifiers_cached[1]
        identifiers = self._provider.list_identifiers()
        self._all_identifiers_cached = (now, identifiers)
        return identifiers

    def load_all(self):
        now = time.monotonic()
        if self._all_cached and not self._is_expired(self._all_cached[0]):
            return self._all_cached[1]
        contexts = self._provider.load_all()
        for ctx in contexts:
            inst = ctx.institutional
            if inst and inst.identifier:
                self._cache[inst.identifier] = (now, ctx)
        self._all_cached = (now, contexts)
        return contexts
