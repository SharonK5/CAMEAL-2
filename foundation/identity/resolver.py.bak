"""
Foundation — Identity Resolver
Resolves identifiers to domain objects.
"""
from typing import Dict, List, Optional, Any
from uuid import UUID

from knowledge.foundation.core.entity import Entity

class Resolver:
    """Resolves identifiers to domain objects."""
    def __init__(self):
        self._registry: Dict[UUID, Entity] = {}

    def register(self, entity: Entity) -> None:
        """Register an entity for resolution."""
        self._registry[entity.id] = entity

    def resolve(self, identifier: UUID) -> Optional[Entity]:
        """Resolve a UUID to an Entity."""
        return self._registry.get(identifier)

    def resolve_namespace(self, namespace: str) -> List[Entity]:
        """Resolve all entities in a namespace."""
        # Simplified: in production, this would query by namespace
        return [e for e in self._registry.values() if hasattr(e, "namespace") and e.namespace == namespace]

    def clear(self) -> None:
        """Clear the registry."""
        self._registry.clear()
