# repository/models.py
"""
Shared data models for all CAMEAL repositories.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional, Dict, Any, List
from enum import Enum


class EntityStatus(str, Enum):
    """Lifecycle status of an entity."""
    ACTIVE = "active"
    ARCHIVED = "archived"
    DELETED = "deleted"
    DRAFT = "draft"
    REVIEW = "review"
    APPROVED = "approved"


class HealthStatus(str, Enum):
    """Health status of a repository."""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"


@dataclass
class BaseEntity:
    """
    Base entity with common fields for all repository objects.

    Every entity stored in any repository must inherit from this class.
    It provides the minimal set of attributes required for traceability,
    provenance, and governance.
    """

    id: str
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)
    version: str = "1.0.0"
    status: EntityStatus = EntityStatus.ACTIVE
    metadata: Dict[str, Any] = field(default_factory=dict)
    tags: List[str] = field(default_factory=list)
    provenance: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        """Convert to a dictionary for serialisation."""
        return {
            "id": self.id,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
            "version": self.version,
            "status": self.status.value,
            "metadata": self.metadata,
            "tags": self.tags,
            "provenance": self.provenance,
        }
