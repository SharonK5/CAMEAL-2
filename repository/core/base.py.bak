# repository/base.py
"""
Abstract base class for all CAMEAL repositories.

All repositories must inherit from Repository and implement the required
methods: get, store, search, delete, start, stop, and health.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional

from .sector import SectorConfig
from .exceptions import EntityNotFoundError, DuplicateEntityError, ValidationError, StorageError, SearchError


class Repository(ABC):
    """
    Abstract base class for all CAMEAL repositories.

    A repository is responsible for the governed storage, retrieval,
    lineage, and lifecycle management of a specific type of information asset.

    All repositories must:
        - Implement CRUD operations (get, store, search, delete).
        - Support the kernel lifecycle (start, stop, health).
        - Accept an optional sector configuration for domain-specific behaviour.
    """

    def __init__(self, sector: Optional[SectorConfig] = None) -> None:
        """
        Initialise the repository.

        Args:
            sector: Optional sector configuration (e.g., agriculture, health).
        """
        self._sector = sector

    @property
    def sector(self) -> Optional[SectorConfig]:
        """Return the sector configuration for this repository."""
        return self._sector

    # ---------- Lifecycle ----------

    @abstractmethod
    def start(self) -> None:
        """Start the repository. Acquire resources, establish connections."""
        pass

    @abstractmethod
    def stop(self) -> None:
        """Stop the repository. Release resources, close connections."""
        pass

    @abstractmethod
    def health(self) -> 'HealthStatus':
        """
        Return the health status of the repository.

        Returns:
            HealthStatus: HEALTHY, DEGRADED, or UNHEALTHY.
        """
        pass

    # ---------- CRUD Operations ----------

    @abstractmethod
    def get(self, id: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve an entity by its unique identifier.

        Args:
            id: The unique identifier of the entity.

        Returns:
            A dictionary representation of the entity, or None if not found.

        Raises:
            EntityNotFoundError: If the entity does not exist (optional).
        """
        pass

    @abstractmethod
    def store(self, obj: Dict[str, Any]) -> str:
        """
        Store an entity.

        Args:
            obj: A dictionary representation of the entity to store.

        Returns:
            The unique identifier assigned to the stored entity.

        Raises:
            DuplicateEntityError: If an entity with the same ID already exists.
            ValidationError: If the object fails validation.
            StorageError: If the underlying storage operation fails.
        """
        pass

    @abstractmethod
    def search(self, query: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Search for entities matching the given query.

        Args:
            query: A dictionary of search criteria (e.g., {"domain": "agriculture"}).

        Returns:
            A list of matching entities as dictionaries.

        Raises:
            SearchError: If the search operation fails.
        """
        pass

    @abstractmethod
    def delete(self, id: str) -> bool:
        """
        Delete an entity by its unique identifier.

        Args:
            id: The unique identifier of the entity to delete.

        Returns:
            True if the entity was deleted, False if it was not found.

        Raises:
            StorageError: If the underlying storage operation fails.
        """
        pass

    # ---------- Convenience Methods ----------

    def exists(self, id: str) -> bool:
        """
        Check if an entity exists.

        Args:
            id: The unique identifier.

        Returns:
            True if the entity exists, False otherwise.
        """
        return self.get(id) is not None

    def list(self, limit: int = 100, offset: int = 0) -> List[Dict[str, Any]]:
        """
        List entities with pagination.

        Args:
            limit: Maximum number of entities to return.
            offset: Number of entities to skip.

        Returns:
            A list of entities.

        Raises:
            NotImplementedError: If the repository does not support listing.
        """
        raise NotImplementedError("list() is not implemented for this repository")
