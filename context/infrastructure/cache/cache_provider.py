"""
Cache Provider – abstract interface for caching.
"""

from abc import ABC, abstractmethod
from typing import Optional, TypeVar, Generic

T = TypeVar('T')


class CacheProvider(ABC, Generic[T]):
    @abstractmethod
    def get(self, key: str) -> Optional[T]:
        """Retrieve an item from the cache."""
        pass

    @abstractmethod
    def set(self, key: str, value: T, ttl_seconds: Optional[int] = None) -> None:
        """Store an item in the cache."""
        pass

    @abstractmethod
    def invalidate(self, key: str) -> None:
        """Remove an item from the cache."""
        pass

    @abstractmethod
    def clear(self) -> None:
        """Clear all items."""
        pass
