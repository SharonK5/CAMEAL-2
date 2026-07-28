# repository/providers/storage.py
from abc import ABC, abstractmethod
from typing import Optional

class StorageProvider(ABC):
    """Abstract base for storage backends."""
    @abstractmethod
    def put(self, key: str, data: bytes, metadata: Optional[dict] = None) -> str:
        pass

    @abstractmethod
    def get_data(self, key: str) -> bytes:
        pass

    @abstractmethod
    def delete(self, key: str) -> None:
        pass

    @abstractmethod
    def exists(self, key: str) -> bool:
        pass

    @abstractmethod
    def list(self, prefix: str = "") -> list:
        pass
