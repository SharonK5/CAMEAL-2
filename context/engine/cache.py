"""
CAMEAL Context Engine Cache

Provides temporary caching for resolved context objects.

Cache hierarchy:

Request
   |
   v
Context Cache
   |
   +-- Hit  ---> Return resolved context
   |
   +-- Miss ---> Resolver pipeline
                    |
                    v
              Registry + Repositories
                    |
                    v
              Store result in cache
"""


from datetime import datetime, timezone, timedelta
from typing import Dict, Optional


class ContextCache:

    def __init__(
        self,
        ttl_minutes: int = 60
    ):
        self.cache = {}
        self.ttl = timedelta(minutes=ttl_minutes)


    def get(
        self,
        context_key: str
    ) -> Optional[dict]:

        entry = self.cache.get(context_key)

        if not entry:
            return None

        if self._expired(entry):
            self.invalidate(context_key)
            return None

        return entry["context"]


    def set(
        self,
        context_key: str,
        context: dict
    ):

        self.cache[context_key] = {

            "context": context,

            "created_at":
                datetime.now(timezone.utc),

            "expires_at":
                datetime.now(timezone.utc)
                + self.ttl
        }


    def invalidate(
        self,
        context_key: str
    ):

        if context_key in self.cache:
            del self.cache[context_key]


    def clear(self):

        self.cache.clear()


    def _expired(
        self,
        entry: dict
    ) -> bool:

        return (
            datetime.now(timezone.utc)
            >
            entry["expires_at"]
        )
