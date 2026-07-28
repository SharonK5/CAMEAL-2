# repository/foundation/registry.py
"""
Central registry for repository instances.

Provides:
- repository discovery
- lifecycle management
- health aggregation
"""

from typing import Dict, Optional, List
from .base import Repository
from .exceptions import RepositoryError


class RepositoryRegistry:
    """Registry of repository instances for service discovery and management."""

    _repositories: Dict[str, Repository] = {}

    @classmethod
    def register(cls, name: str, repo: Repository) -> None:
        """
        Register a repository instance.

        Args:
            name: Unique identifier for the repository.
            repo: Repository instance.
        """
        cls._repositories[name] = repo

    @classmethod
    def get(cls, name: str) -> Optional[Repository]:
        """
        Retrieve a repository by name.

        Args:
            name: Repository identifier.

        Returns:
            The repository instance, or None if not found.
        """
        return cls._repositories.get(name)

    @classmethod
    def require(cls, name: str) -> Repository:
        """
        Retrieve a repository, raising if not found.

        Args:
            name: Repository identifier.

        Returns:
            The repository instance.

        Raises:
            RepositoryError: If the repository is not found.
        """
        repo = cls.get(name)
        if repo is None:
            raise RepositoryError(f"Repository '{name}' not found")
        return repo

    @classmethod
    def list(cls) -> Dict[str, Repository]:
        """Return a copy of all registered repositories."""
        return cls._repositories.copy()

    @classmethod
    def names(cls) -> List[str]:
        """Return a list of registered repository names."""
        return list(cls._repositories.keys())

    @classmethod
    def start_all(cls) -> None:
        """Start all registered repositories."""
        for repo in cls._repositories.values():
            repo.start()

    @classmethod
    def stop_all(cls) -> None:
        """Stop all registered repositories."""
        for repo in cls._repositories.values():
            repo.stop()

    @classmethod
    def health_all(cls) -> Dict[str, dict]:
        """
        Check health of all registered repositories.

        Returns:
            A dictionary mapping repository name to health status.
        """
        from .models import HealthStatus

        result = {}
        for name, repo in cls._repositories.items():
            try:
                status = repo.health()
                result[name] = {
                    "status": status.value,
                    "healthy": status == HealthStatus.HEALTHY,
                }
            except Exception as e:
                result[name] = {
                    "status": "unhealthy",
                    "error": str(e),
                }
        return result

    @classmethod
    def clear(cls) -> None:
        """Clear all registered repositories (for testing)."""
        cls._repositories.clear()
