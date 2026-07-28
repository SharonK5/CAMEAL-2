# repository/registry.py
"""
Central registry for repository instances.
"""

from typing import Dict, Optional, Type
from .base import Repository
from .exceptions import RepositoryError


class RepositoryRegistry:
    """Registry of repository instances for service discovery."""

    _repositories: Dict[str, Repository] = {}

    @classmethod
    def register(cls, name: str, repo: Repository) -> None:
        """Register a repository instance."""
        cls._repositories[name] = repo

    @classmethod
    def get(cls, name: str) -> Optional[Repository]:
        """Retrieve a repository by name."""
        return cls._repositories.get(name)

    @classmethod
    def require(cls, name: str) -> Repository:
        """Retrieve a repository, raising if not found."""
        repo = cls.get(name)
        if repo is None:
            raise RepositoryError(f"Repository '{name}' not found")
        return repo

    @classmethod
    def list(cls) -> Dict[str, Repository]:
        """Return a copy of the registry."""
        return cls._repositories.copy()

    @classmethod
    def clear(cls) -> None:
        """Clear all repositories (for testing)."""
        cls._repositories.clear()
