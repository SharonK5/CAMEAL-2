"""
Local filesystem connector.

Provides access to files and directories on the local machine.
"""

from pathlib import Path
from typing import Dict, Iterator, List


class LocalConnector:
    """Connector for the local filesystem."""

    connector_name = "local"

    def __init__(self, root: str):
        self.root = Path(root)

    def connect(self) -> bool:
        """Verify the root directory exists."""
        return self.root.exists()

    def disconnect(self) -> None:
        """No persistent connection required."""
        pass

    def discover(self) -> List[Path]:
        """Return all files beneath the root."""
        return [
            p for p in self.root.rglob("*")
            if p.is_file()
        ]

    def read(self, path: str):
        """Read a file as bytes."""
        return Path(path).read_bytes()

    def metadata(self, path: str) -> Dict:
        p = Path(path)

        stat = p.stat()

        return {
            "name": p.name,
            "path": str(p),
            "size": stat.st_size,
            "modified": stat.st_mtime,
            "extension": p.suffix.lower(),
        }

    def health(self) -> Dict:
        return {
            "connector": self.connector_name,
            "available": self.root.exists(),
        }
