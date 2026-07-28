"""
Foundation — Metadata Registry
Central metadata registry.
"""
from typing import Dict, List, Optional
from uuid import UUID

from knowledge.foundation.metadata.model import MetadataModel

class MetadataRegistry:
    """Central metadata registry."""
    def __init__(self):
        self._registry: Dict[UUID, MetadataModel] = {}

    def register(self, schema: MetadataModel) -> UUID:
        """Register a metadata schema."""
        self._registry[schema.schema_id] = schema
        return schema.schema_id

    def get(self, schema_id: UUID) -> Optional[MetadataModel]:
        """Get a metadata schema by ID."""
        return self._registry.get(schema_id)

    def list(self) -> list[MetadataModel]:
        """List all registered schemas."""
        return list(self._registry.values())

    def get_by_name(self, name: str) -> Optional[MetadataModel]:
        """Get a schema by name."""
        for schema in self._registry.values():
            if schema.name == name:
                return schema
        return None
