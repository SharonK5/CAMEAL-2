# repository/governance_memory/metadata_repository/models.py
from dataclasses import dataclass, field
from typing import Optional, Dict, Any, List

from ...foundation.models import BaseEntity


@dataclass
class ProvenanceRecord(BaseEntity):
    """Provenance information for an entity."""
    entity_id: str
    source: str
    source_id: Optional[str] = None
    ingested_by: Optional[str] = None
    original_source: Optional[str] = None
    transformation: Optional[str] = None
    version: str = "1.0.0"


@dataclass
class LineageRecord(BaseEntity):
    """Lineage relationship for an entity."""
    entity_id: str
    parent_ids: List[str] = field(default_factory=list)
    child_ids: List[str] = field(default_factory=list)
    derivation: Optional[str] = None


@dataclass
class GovernanceRecord(BaseEntity):
    """Governance metadata for an entity."""
    entity_id: str
    jurisdiction: Optional[str] = None
    classification: Optional[str] = None
    consent: Optional[bool] = None
    retention_period: Optional[str] = None
    data_controller: Optional[str] = None


@dataclass
class AuditEntry(BaseEntity):
    """Audit log entry."""
    entity_id: str
    actor: str
    action: str
    timestamp: str
    details: Dict[str, Any] = field(default_factory=dict)
