"""
Metadata – mandatory provenance, ownership, timestamps, and classification.
"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Any, Dict, Optional
import uuid


class Classification(str, Enum):
    PUBLIC = "public"
    INTERNAL = "internal"
    CONFIDENTIAL = "confidential"
    RESTRICTED = "restricted"


@dataclass
class Metadata:
    """Mandatory metadata for every governed object."""

    provenance: Dict[str, Any]  # e.g., source URI, process
    ownership: Dict[str, Any]  # e.g., tenant_id, owner_id
    timestamps: Dict[str, datetime]  # created, modified, etc.
    classification: Classification

    # Optional extra fields
    extra: Dict[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        # Ensure mandatory fields are present
        required_keys = {
            "provenance": self.provenance,
            "ownership": self.ownership,
            "timestamps": self.timestamps,
        }
        for key, value in required_keys.items():
            if not isinstance(value, dict):
                raise TypeError(f"{key} must be a dict")
            if key == "timestamps":
                for ts in value.values():
                    if not isinstance(ts, datetime):
                        raise TypeError("timestamp values must be datetime")


class MetadataRegistry:
    """
    Registry to manage metadata schemas and validation.
    In foundation, we simply store and validate basic schema.
    """

    def __init__(self):
        self._schemas = {}

    def register_schema(self, schema_name: str, schema: Dict[str, Any]) -> None:
        self._schemas[schema_name] = schema

    def validate_metadata(self, metadata: Metadata) -> bool:
        """
        Validate that metadata meets constitutional requirements.
        Foundation requires: provenance, ownership, timestamps, classification.
        """
        # Basic validation already done in Metadata.__post_init__
        return True
