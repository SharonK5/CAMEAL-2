# repository/data_memory/evidence_repository/repository.py
import uuid
import logging
from typing import Dict, Any, List, Optional

from ...foundation.base import Repository
from ...foundation.exceptions import EntityNotFoundError, DuplicateEntityError
from ...foundation.events import EvidenceValidated

from .models import EvidenceObject, EvidenceClaim
from .validators import EvidenceValidator

from kernel.events import EventBus
from kernel.lifecycle import HealthStatus

logger = logging.getLogger(__name__)


class EvidenceRepository(Repository):
    """
    Repository for validated evidence and claims.
    """

    def __init__(
        self,
        event_bus: Optional[EventBus] = None,
        sector=None,
    ):
        super().__init__(event_bus=event_bus, sector=sector)
        self._evidence: Dict[str, EvidenceObject] = {}
        self._validator = EvidenceValidator()

    def start(self) -> None:
        self._initialized = True
        self._running = True
        logger.info("EvidenceRepository started")

    def stop(self) -> None:
        self._initialized = False
        self._running = False
        logger.info("EvidenceRepository stopped")

    def health(self) -> HealthStatus:
        return HealthStatus.HEALTHY if self._initialized else HealthStatus.UNHEALTHY

    # ---------- Evidence Operations ----------
    def store_evidence(self, evidence: EvidenceObject) -> str:
        """Store an evidence object."""
        self._validator.validate_evidence(evidence)

        if evidence.id in self._evidence:
            raise DuplicateEntityError(f"Evidence with id '{evidence.id}' already exists")

        self._evidence[evidence.id] = evidence
        self.publish_event(EvidenceValidated(
            repository_name="evidence",
            entity_id=evidence.id,
            payload={"title": evidence.title, "validated": evidence.validated},
        ))
        return evidence.id

    def get_evidence(self, evidence_id: str) -> Optional[EvidenceObject]:
        return self._evidence.get(evidence_id)

    def validate_evidence(self, evidence_id: str, validator: str) -> bool:
        """Mark evidence as validated."""
        evidence = self._evidence.get(evidence_id)
        if not evidence:
            raise EntityNotFoundError(f"Evidence '{evidence_id}' not found")

        evidence.validated = True
        evidence.validator = validator
        evidence.validation_date = datetime.now().isoformat()
        evidence.touch()

        self.publish_event(EvidenceValidated(
            repository_name="evidence",
            entity_id=evidence_id,
            payload={"validator": validator},
        ))
        return True

    def query_evidence(
        self,
        query_text: str,
        filters: Optional[Dict[str, Any]] = None
    ) -> List[EvidenceObject]:
        """Query evidence by text and optional filters."""
        results = []
        for ev in self._evidence.values():
            # Check text match
            text_match = (
                query_text.lower() in ev.title.lower() or
                any(query_text.lower() in claim.claim.lower() for claim in ev.claims)
            )
            if not text_match:
                continue

            # Apply filters
            if filters:
                match = True
                for key, value in filters.items():
                    if key == "domain" and ev.domain != value:
                        match = False
                        break
                    elif key == "jurisdiction" and ev.jurisdiction != value:
                        match = False
                        break
                    elif key == "validated" and ev.validated != value:
                        match = False
                        break
                if not match:
                    continue

            results.append(ev)

        return results

    # ---------- Base Repository ----------
    def get(self, entity_id: str) -> Optional[Dict[str, Any]]:
        ev = self.get_evidence(entity_id)
        return ev.to_dict() if ev else None

    def store(self, obj: Dict[str, Any]) -> str:
        evidence = EvidenceObject(**obj)
        return self.store_evidence(evidence)

    def update(self, entity_id: str, changes: Dict[str, Any]) -> str:
        ev = self._evidence.get(entity_id)
        if not ev:
            raise EntityNotFoundError(f"Evidence '{entity_id}' not found")

        for key, value in changes.items():
            if hasattr(ev, key):
                setattr(ev, key, value)
        ev.touch()
        return entity_id

    def search(self, query: Dict[str, Any]) -> List[Dict[str, Any]]:
        text = query.get("text", "")
        filters = {k: v for k, v in query.items() if k != "text"}
        results = self.query_evidence(text, filters)
        return [r.to_dict() for r in results]

    def delete(self, entity_id: str) -> bool:
        if entity_id in self._evidence:
            del self._evidence[entity_id]
            return True
        return False
