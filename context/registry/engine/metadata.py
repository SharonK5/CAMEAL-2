"""
context/registry/engine/metadata.py

Registry Metadata Service

Provides standardized metadata access
for CAMEAL registry entities.
"""

from dataclasses import dataclass, field
from typing import Any, Dict, Optional
from datetime import datetime, timezone


@dataclass
class RegistryMetadata:
    """
    Standard metadata representation
    for registry entries.
    """

    name: str

    dimension: str

    entity_type: Optional[str] = None

    description: Optional[str] = None

    active: bool = True

    version: Optional[str] = None

    identifiers: Dict[str, Any] = field(default_factory=dict)

    aliases: list[str] = field(default_factory=list)

    parent: Optional[str] = None

    attributes: Dict[str, Any] = field(default_factory=dict)

    provenance: Dict[str, Any] = field(default_factory=dict)

    created_at: Optional[str] = None

    updated_at: Optional[str] = None


class MetadataManager:
    """
    Provides metadata operations
    over registry entries.
    """

    def __init__(self, registry_index):

        self.index = registry_index


    # -------------------------------------------------
    # Retrieve metadata
    # -------------------------------------------------

    def get(
        self,
        dimension: str,
        entity: str,
    ) -> Optional[RegistryMetadata]:

        record = self.index.get(
            dimension,
            entity
        )

        if record is None:
            return None

        return self._build_metadata(
            dimension,
            entity,
            record
        )


    # -------------------------------------------------
    # Convert raw registry entry
    # -------------------------------------------------

    def _build_metadata(
        self,
        dimension,
        entity,
        record,
    ):

        return RegistryMetadata(

            name=entity,

            dimension=dimension,

            entity_type=record.get(
                "type"
            ),

            description=record.get(
                "description"
            ),

            active=record.get(
                "active",
                True
            ),

            version=record.get(
                "version"
            ),

            identifiers=record.get(
                "identifiers",
                {}
            ),

            aliases=record.get(
                "aliases",
                []
            ),

            parent=record.get(
                "parent"
            ),

            attributes=record.get(
                "attributes",
                {}
            ),

            provenance=record.get(
                "provenance",
                {}
            ),

            created_at=record.get(
                "created_at"
            ),

            updated_at=record.get(
                "updated_at"
            ),
        )


    # -------------------------------------------------
    # Metadata checks
    # -------------------------------------------------

    def exists(
        self,
        dimension,
        entity
    ):

        return (
            self.index.get(
                dimension,
                entity
            )
            is not None
        )


    def is_active(
        self,
        dimension,
        entity
    ):

        metadata = self.get(
            dimension,
            entity
        )

        if metadata is None:
            return False

        return metadata.active


    # -------------------------------------------------
    # Attribute access
    # -------------------------------------------------

    def attribute(
        self,
        dimension,
        entity,
        key,
        default=None,
    ):

        metadata = self.get(
            dimension,
            entity
        )

        if metadata is None:
            return default

        return metadata.attributes.get(
            key,
            default
        )


    # -------------------------------------------------
    # Provenance
    # -------------------------------------------------

    def provenance(
        self,
        dimension,
        entity
    ):

        metadata = self.get(
            dimension,
            entity
        )

        if metadata is None:
            return {}

        return metadata.provenance


    # -------------------------------------------------
    # Export
    # -------------------------------------------------

    def export(
        self,
        dimension,
        entity
    ):

        metadata = self.get(
            dimension,
            entity
        )

        if metadata is None:
            return None

        return metadata.__dict__
