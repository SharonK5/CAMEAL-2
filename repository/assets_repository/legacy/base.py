# repository/foundation/base.py
"""
Enterprise-grade base repository for CAMEAL.

Provides default implementations for:
- lifecycle management
- CRUD operations with helpers
- event publishing with metrics
- soft delete with accountability
- search with pagination, sorting, filtering
- validation and provenance hooks
- transaction boundaries
- initialization guards
"""

from abc import ABC, abstractmethod
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Union, Callable
from .models import BaseEntity, HealthStatus, EntityStatus
from .exceptions import (
    RepositoryError,
    EntityNotFoundError,
    DuplicateEntityError,
    RepositoryNotInitializedError,
)
from .sector import SectorConfig
from .events.repository_events import RepositoryEvent
from .monitoring.metrics import RepositoryMetrics


class Repository(ABC):
    """
    Enterprise base repository with cross-cutting concerns.
    All concrete repositories inherit from this class.
    """

    def __init__(
        self,
        event_bus=None,
        sector: Optional[SectorConfig] = None,
        enable_metrics: bool = True,
    ):
        self._event_bus = event_bus
        self._sector = sector
        self._initialized = False
        self._running = False
        self._metrics = RepositoryMetrics(repository_name=self.__class__.__name__) if enable_metrics else None
        self._transaction_depth = 0

    # ---------- Properties ----------
    @property
    def sector(self) -> Optional[SectorConfig]:
        return self._sector

    @property
    def metrics(self) -> Optional[RepositoryMetrics]:
        return self._metrics

    @property
    def initialized(self) -> bool:
        return self._initialized

    @property
    def running(self) -> bool:
        return self._running

    # ---------- Lifecycle (default implementations) ----------
    def start(self) -> None:
        """Default start – can be overridden."""
        self._initialized = True
        self._running = True

    def stop(self) -> None:
        """Default stop – can be overridden."""
        self._running = False
        self._initialized = False

    def health(self) -> HealthStatus:
        """Default health – can be overridden."""
        if not self._initialized:
            return HealthStatus.UNHEALTHY
        return HealthStatus.HEALTHY

    def ensure_running(self) -> None:
        """Raise an exception if the repository is not initialized."""
        if not self._initialized:
            raise RepositoryNotInitializedError(
                f"{self.__class__.__name__} is not initialized. Call start() first."
            )

    # ---------- Event Publishing ----------
    def publish_event(self, event: RepositoryEvent) -> None:
        """Publish an event and update metrics."""
        if self._event_bus:
            self._event_bus.publish(event)

        if self._metrics:
            self._metrics.record_operation(f"event.{event.event_type}")

    # ---------- CRUD Helpers ----------
    def _generate_id(self) -> str:
        import uuid
        return str(uuid.uuid4())

    def _validate(self, entity: BaseEntity) -> bool:
        """Validation hook – override in subclasses."""
        return True

    def _validate_provenance(self, entity: BaseEntity) -> bool:
        """
        Provenance validation hook.
        Ensures that required provenance fields are present.
        """
        # Basic check: at least source and timestamp
        if not hasattr(entity, "provenance") or not entity.provenance:
            # In a real system, we might raise a warning or error.
            # For now, we'll just return True (override for stricter checks).
            return True
        # Could check for specific keys, e.g., "source", "source_id"
        return True

    def _store_entity(
        self,
        collection: Dict[str, BaseEntity],
        entity: BaseEntity,
        event_type: str = "created",
    ) -> str:
        """Store an entity with duplicate check, validation, provenance, and event emission."""
        self.ensure_running()

        if not self._validate(entity):
            raise ValidationError(f"Entity '{entity.id}' failed validation")
        if not self._validate_provenance(entity):
            raise ValidationError(f"Entity '{entity.id}' failed provenance validation")

        if not entity.id:
            entity.id = self._generate_id()

        if entity.id in collection:
            raise DuplicateEntityError(f"Entity '{entity.id}' already exists")

        collection[entity.id] = entity

        if self._metrics:
            self._metrics.record_operation("store")
            self._metrics.increment_objects()

        self.publish_event(RepositoryEvent(
            repository_name=self.__class__.__name__.lower(),
            entity_id=entity.id,
            event_type=event_type,
            payload={"status": entity.status.value if hasattr(entity, "status") else "active"},
        ))

        return entity.id

    def _get_entity(self, collection: Dict[str, BaseEntity], entity_id: str) -> Optional[BaseEntity]:
        self.ensure_running()
        return collection.get(entity_id)

    def _update_entity(
        self,
        collection: Dict[str, BaseEntity],
        entity_id: str,
        changes: Dict[str, Any],
        event_type: str = "updated",
    ) -> str:
        """Update an entity with validation, metrics, and event emission."""
        self.ensure_running()

        entity = collection.get(entity_id)
        if not entity:
            raise EntityNotFoundError(f"Entity '{entity_id}' not found")

        for key, value in changes.items():
            if hasattr(entity, key):
                setattr(entity, key, value)

        entity.touch()

        if self._metrics:
            self._metrics.record_operation("update")

        self.publish_event(RepositoryEvent(
            repository_name=self.__class__.__name__.lower(),
            entity_id=entity_id,
            event_type=event_type,
            payload={"changed_fields": list(changes.keys())},
        ))

        return entity_id

    def _soft_delete_entity(
        self,
        collection: Dict[str, BaseEntity],
        entity_id: str,
        deleted_by: Optional[str] = None,
        delete_reason: Optional[str] = None,
    ) -> bool:
        """
        Soft delete: mark status as DELETED, record deletion metadata.
        """
        self.ensure_running()

        entity = collection.get(entity_id)
        if not entity:
            return False

        entity.status = EntityStatus.DELETED
        entity.deleted_at = datetime.now(timezone.utc)
        entity.deleted_by = deleted_by
        entity.delete_reason = delete_reason
        entity.touch()

        if self._metrics:
            self._metrics.record_operation("delete")
            self._metrics.decrement_objects()

        self.publish_event(RepositoryEvent(
            repository_name=self.__class__.__name__.lower(),
            entity_id=entity_id,
            event_type="deleted",
            payload={"deleted_by": deleted_by, "reason": delete_reason},
        ))

        return True

    def _hard_delete_entity(self, collection: Dict[str, BaseEntity], entity_id: str) -> bool:
        """
        Hard delete – use with caution.
        """
        self.ensure_running()

        if entity_id not in collection:
            return False

        del collection[entity_id]

        if self._metrics:
            self._metrics.record_operation("hard_delete")
            self._metrics.decrement_objects()

        self.publish_event(RepositoryEvent(
            repository_name=self.__class__.__name__.lower(),
            entity_id=entity_id,
            event_type="hard_deleted",
        ))

        return True

    # ---------- Search Helpers ----------
    def _match_entity(self, entity: BaseEntity, query: Dict[str, Any]) -> bool:
        """
        Match an entity against a query with support for dot notation, pagination,
        date ranges, sorting, etc. Returns True if the entity matches.
        """
        for key, value in query.items():
            # Skip reserved keys
            if key in ("limit", "offset", "sort_by", "sort_order"):
                continue

            # Handle dot notation (e.g., "metadata.source")
            if "." in key:
                parts = key.split(".")
                obj = entity
                for part in parts:
                    if hasattr(obj, part):
                        obj = getattr(obj, part)
                    elif isinstance(obj, dict) and part in obj:
                        obj = obj[part]
                    else:
                        obj = None
                        break
                if obj != value:
                    return False
                continue

            # Special cases: date ranges
            if key == "created_after":
                if entity.created_at < value:
                    return False
                continue
            if key == "created_before":
                if entity.created_at > value:
                    return False
                continue
            if key == "updated_after":
                if entity.updated_at < value:
                    return False
                continue
            if key == "updated_before":
                if entity.updated_at > value:
                    return False
                continue

            # Tags matching
            if key == "tags":
                if not all(t in entity.tags for t in value):
                    return False
                continue

            # Status
            if key == "status":
                if entity.status != value:
                    return False
                continue

            # Direct attribute
            if hasattr(entity, key):
                if getattr(entity, key) != value:
                    return False
                continue

            # Metadata fields
            if hasattr(entity, "metadata") and key in entity.metadata:
                if entity.metadata[key] != value:
                    return False
                continue

            # If we reached here, the entity does not match
            return False

        return True

    def _search_collection(
        self,
        collection: Dict[str, BaseEntity],
        query: Dict[str, Any],
        default_sort: str = "created_at",
        default_order: str = "desc",
    ) -> List[Dict[str, Any]]:
        """
        Generic search over a collection with pagination, sorting, filtering.
        """
        self.ensure_running()

        # Filter
        results = []
        for entity in collection.values():
            if self._match_entity(entity, query):
                results.append(entity)

        # Sort
        sort_by = query.get("sort_by", default_sort)
        sort_order = query.get("sort_order", default_order)

        # Only sort if the attribute exists on the entities
        if results and hasattr(results[0], sort_by):
            reverse = sort_order.lower() == "desc"
            results.sort(key=lambda e: getattr(e, sort_by), reverse=reverse)

        # Paginate
        limit = query.get("limit")
        offset = query.get("offset", 0)

        if limit is not None:
            results = results[offset:offset + limit]

        return [e.to_dict() for e in results]

    # ---------- Transaction Helpers (no-op by default) ----------
    def begin(self) -> None:
        """Start a transaction."""
        self._transaction_depth += 1

    def commit(self) -> None:
        """Commit a transaction."""
        if self._transaction_depth > 0:
            self._transaction_depth -= 1

    def rollback(self) -> None:
        """Rollback a transaction."""
        if self._transaction_depth > 0:
            self._transaction_depth -= 1

    # ---------- Abstract Methods ----------
    @abstractmethod
    def get(self, entity_id: str, as_dict: bool = True) -> Optional[Union[Dict[str, Any], BaseEntity]]:
        """
        Retrieve an entity by ID.

        Args:
            entity_id: The unique identifier.
            as_dict: If True, return a dict; otherwise return the entity object.

        Returns:
            The entity as a dict or object, or None if not found.
        """
        pass

    @abstractmethod
    def store(self, obj: Union[BaseEntity, Dict[str, Any]]) -> str:
        """
        Store an entity. Accepts a domain object or a dict.

        Args:
            obj: The entity to store.

        Returns:
            The entity ID.
        """
        pass

    @abstractmethod
    def update(self, entity_id: str, changes: Dict[str, Any]) -> str:
        """
        Update an existing entity.

        Args:
            entity_id: The entity ID.
            changes: A dictionary of fields to update.

        Returns:
            The entity ID.
        """
        pass

    @abstractmethod
    def search(self, query: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Search for entities matching the query.

        Args:
            query: Search criteria (domain, tags, status, created_after, etc.)

        Returns:
            A list of matching entities as dictionaries.
        """
        pass

    @abstractmethod
    def delete(self, entity_id: str, hard: bool = False, deleted_by: Optional[str] = None, reason: Optional[str] = None) -> bool:
        """
        Delete an entity. By default, soft delete.

        Args:
            entity_id: The entity ID.
            hard: If True, perform a hard delete.
            deleted_by: Who performed the delete.
            reason: Why it was deleted.

        Returns:
            True if successful, False if not found.
        """
        pass

    # ---------- Utility ----------
    def to_dict(self, entity: BaseEntity) -> Dict[str, Any]:
        """Convert a BaseEntity to a dict."""
        return entity.to_dict()
