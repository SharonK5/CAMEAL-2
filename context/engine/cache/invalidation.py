"""
CAMEAL Context Cache Invalidation Engine

Removes stale context resolutions when
underlying context changes.
"""


class CacheInvalidator:


    def __init__(self, cache_backend):

        self.cache = cache_backend



    def invalidate(self, key: str):

        self.cache.delete(key)



    def invalidate_by_prefix(
        self,
        prefix: str
    ):

        keys = self.cache.keys()

        for key in keys:

            if key.startswith(prefix):
                self.cache.delete(key)



    def invalidate_asset(
        self,
        asset_id: str
    ):

        prefix = (
            f"context:asset:{asset_id}"
        )

        self.invalidate_by_prefix(prefix)



    def invalidate_context_change(
        self,
        dimension: str
    ):

        prefix = (
            f"context:"
        )

        # Future extension:
        # use dimension indexes

        self.invalidate_by_prefix(prefix)
