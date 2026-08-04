# repository/data_memory/raw_repository/storage.py
import hashlib
from typing import Optional, List

from ...foundation.providers import StorageProvider


class RawStorage:
    """
    Storage abstraction for raw data.

    Wraps the kernel's StorageProvider with a repository‑specific layer.
    """

    def __init__(self, storage_provider: StorageProvider, base_path: str = "raw/"):
        self._storage = storage_provider
        self._base_path = base_path.rstrip("/") + "/"

    def store(self, data: bytes, relative_path: str, metadata: Optional[dict] = None) -> str:
        """Store raw data and return the full path."""
        full_path = f"{self._base_path}{relative_path}"
        self._storage.put(full_path, data, metadata)
        return full_path

    def get(self, path: str) -> bytes:
        """Retrieve raw data by path."""
        return self._storage.get_data(path)

    def delete(self, path: str) -> None:
        """Delete raw data by path."""
        self._storage.delete(path)

    def exists(self, path: str) -> bool:
        """Check if a path exists."""
        return self._storage.exists(path)

    def list(self, prefix: str = "") -> List[str]:
        """List files under a prefix."""
        return self._storage.list(prefix)

    @staticmethod
    def compute_hash(data: bytes) -> str:
        """Compute SHA‑256 hash of data."""
        return hashlib.sha256(data).hexdigest()
