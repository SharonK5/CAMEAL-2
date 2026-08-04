# repository/governance_memory/metadata_repository/repository.py
import uuid
import logging
from typing import Dict, Any, List, Optional

from ...foundation.base import Repository
from ...foundation.exceptions import EntityNotFoundError
from ...foundation.events import RepositoryEvent

from .models import ProvenanceRecord, LineageRecord, GovernanceRecord, AuditEntry

from kernel.events import EventBus
from kernel.lifecycle import HealthStatus

logger = logging.getLogger(__name__)


class MetadataRepository(Repository):
    """
    Repository for governance metadata: provenance, lineage, audit, compliance.
    """

    def __init__(
        self,
        event_bus: Optional[EventBus] = None,
        sector=None,
    ):
        super().__init__(event_bus=event_bus, sector=sector)
        self._provenance: Dict[str, ProvenanceRecord] = {}
        self._lineage: Dict[str, LineageRecord] = {}
        self._governance: Dict[str, GovernanceRecord] = {}
        self._audit: Dict[str, AuditEntry] = {}

    def start(self) -> None:
        self._initialized = True
        self._running = True
        logger.info("MetadataRepository started")

    def stop(self) -> None:
        self._initialized = False
        self._running = False
        logger.info("MetadataRepository stopped")

    def health(self) -> HealthStatus:
        return HealthStatus.HEALTHY if self._initialized else HealthStatus.UNHEALTHY

    # ---------- Provenance ----------
    def add_provenance(self, provenance: ProvenanceRecord) -> str:
        """Add or update a provenance record."""
        self._provenance[provenance.entity_id] = provenance
        self.publish_event(RepositoryEvent(
            repository_name="metadata",
            entity_id=provenance.entity_id,
            event_type="provenance_updated",
        ))
        return provenance.entity_id

    def get_provenance(self, entity_id: str) -> Optional[ProvenanceRecord]:
        return self._provenance.get(entity_id)

    # ---------- Lineage ----------
    def add_lineage(self, lineage: LineageRecord) -> str:
        """Add or update a lineage record."""
        self._lineage[lineage.entity_id] = lineage
        return lineage.entity_id

    def get_lineage(self, entity_id: str) -> Optional[LineageRecord]:
        return self._lineage.get(entity_id)

    # ---------- Governance ----------
    def add_governance(self, governance: GovernanceRecord) -> str:
        """Add or update a governance record."""
        self._governance[governance.entity_id] = governance
        return governance.entity_id

    def get_governance(self, entity_id: str) -> Optional[GovernanceRecord]:
        return self._governance.get(entity_id)

    # ---------- Audit ----------
    def add_audit_entry(self, entry: AuditEntry) -> str:
        """Add an audit entry."""
        if not entry.id:
            entry.id = str(uuid.uuid4())
        self._audit[entry.id] = entry
        return entry.id

    def get_audit_history(self, entity_id: str) -> List[AuditEntry]:
        """Get all audit entries for a given entity."""
        return [e for e in self._audit.values() if e.entity_id == entity_id]

    # ---------- Base Repository ----------
    def get(self, entity_id: str) -> Optional[Dict[str, Any]]:
        """Retrieve metadata by entity ID."""
        if entity_id in self._provenance:
            return self._provenance[entity_id].to_dict()
        if entity_id in self._lineage:
            return self._lineage[entity_id].to_dict()
        if entity_id in self._governance:
            return self._governance[entity_id].to_dict()
        return None

    def store(self, obj: Dict[str, Any]) -> str:
        """Store a metadata record."""
        obj_type = obj.get("type")
        if obj_type == "provenance":
            return self.add_provenance(ProvenanceRecord(**obj))
        elif obj_type == "lineage":
            return self.add_lineage(LineageRecord(**obj))
        elif obj_type == "governance":
            return self.add_governance(GovernanceRecord(**obj))
        elif obj_type == "audit":
            return self.add_audit_entry(AuditEntry(**obj))
        else:
            raise ValueError(f"Unknown metadata type: {obj_type}")

    def update(self, entity_id: str, changes: Dict[str, Any]) -> str:
        """Update a metadata record (generic)."""
        # For simplicity, we'll try provenance first, then others.
        if entity_id in self._provenance:
            for key, value in changes.items():
                if hasattr(self._provenance[entity_id], key):
                    setattr(self._provenance[entity_id], key, value)
            self._provenance[entity_id].touch()
            return entity_id
        elif entity_id in self._lineage:
            for key, value in changes.items():
                if hasattr(self._lineage[entity_id], key):
                    setattr(self._lineage[entity_id], key, value)
            self._lineage[entity_id].touch()
            return entity_id
        else:
            raise EntityNotFoundError(f"Entity '{entity_id}' not found in metadata repository")

    def search(self, query: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Search metadata records."""
        results = []
        for record in self._provenance.values():
            if query.get("entity_id") == record.entity_id:
                results.append(record.to_dict())
        for record in self._lineage.values():
            if query.get("entity_id") == record.entity_id:
                results.append(record.to_dict())
        return results

    def delete(self, entity_id: str) -> bool:
        """Delete all metadata associated with an entity."""
        deleted = False
        if entity_id in self._provenance:
            del self._provenance[entity_id]
            deleted = True
        if entity_id in self._lineage:
            del self._lineage[entity_id]
            deleted = True
        if entity_id in self._governance:
            del self._governance[entity_id]
            deleted = True
        return deleted
