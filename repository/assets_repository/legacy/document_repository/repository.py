# repository/decision_memory/document_repository/repository.py
import uuid
import logging
from datetime import datetime
from typing import Dict, Any, List, Optional

from ...foundation.base import Repository
from ...foundation.exceptions import EntityNotFoundError, DuplicateEntityError
from ...foundation.events import RepositoryEvent

from .models import Draft, ReviewedDocument, ApprovedDocument, DocumentVersion
from .validators import DocumentValidator

from kernel.events import EventBus
from kernel.lifecycle import HealthStatus

logger = logging.getLogger(__name__)


class DocumentRepository(Repository):
    """Repository for documents (drafts, reviewed, approved)."""

    def __init__(self, event_bus: Optional[EventBus] = None, sector=None):
        super().__init__(event_bus=event_bus, sector=sector)
        self._drafts: Dict[str, Draft] = {}
        self._reviewed: Dict[str, ReviewedDocument] = {}
        self._approved: Dict[str, ApprovedDocument] = {}
        self._validator = DocumentValidator()

    def start(self) -> None:
        self._initialized = True
        self._running = True
        logger.info("DocumentRepository started")

    def stop(self) -> None:
        self._initialized = False
        self._running = False
        logger.info("DocumentRepository stopped")

    def health(self) -> HealthStatus:
        return HealthStatus.HEALTHY if self._initialized else HealthStatus.UNHEALTHY

    # ---------- Drafts ----------
    def store_draft(self, draft: Draft) -> str:
        self._validator.validate_draft(draft)
        if not draft.id:
            draft.id = str(uuid.uuid4())
        if draft.id in self._drafts:
            raise DuplicateEntityError(f"Draft '{draft.id}' already exists")
        self._drafts[draft.id] = draft
        self.publish_event(RepositoryEvent(
            repository_name="document",
            entity_id=draft.id,
            event_type="created",
            payload={"title": draft.title, "domain": draft.domain},
        ))
        return draft.id

    def get_draft(self, draft_id: str) -> Optional[Draft]:
        return self._drafts.get(draft_id)

    def update_draft(self, draft_id: str, changes: Dict[str, Any]) -> str:
        draft = self._drafts.get(draft_id)
        if not draft:
            raise EntityNotFoundError(f"Draft '{draft_id}' not found")
        for key, value in changes.items():
            if hasattr(draft, key):
                setattr(draft, key, value)
        draft.touch()
        return draft_id

    def add_draft_version(self, draft_id: str, version: DocumentVersion) -> str:
        draft = self._drafts.get(draft_id)
        if not draft:
            raise EntityNotFoundError(f"Draft '{draft_id}' not found")
        if not version.id:
            version.id = str(uuid.uuid4())
        draft.versions.append(version)
        draft.touch()
        return version.id

    def submit_for_review(self, draft_id: str) -> bool:
        draft = self._drafts.get(draft_id)
        if not draft:
            raise EntityNotFoundError(f"Draft '{draft_id}' not found")
        draft.status = "under_review"
        draft.touch()
        return True

    # ---------- Reviewed Documents ----------
    def store_reviewed_document(self, reviewed: ReviewedDocument) -> str:
        self._validator.validate_reviewed_document(reviewed)
        if not reviewed.id:
            reviewed.id = str(uuid.uuid4())
        if reviewed.id in self._reviewed:
            raise DuplicateEntityError(f"Reviewed document '{reviewed.id}' already exists")
        # Ensure the referenced draft exists
        if reviewed.draft_id not in self._drafts:
            raise EntityNotFoundError(f"Draft '{reviewed.draft_id}' not found")
        self._reviewed[reviewed.id] = reviewed
        return reviewed.id

    def get_reviewed_document(self, reviewed_id: str) -> Optional[ReviewedDocument]:
        return self._reviewed.get(reviewed_id)

    # ---------- Approved Documents ----------
    def store_approved_document(self, approved: ApprovedDocument) -> str:
        self._validator.validate_approved_document(approved)
        if not approved.id:
            approved.id = str(uuid.uuid4())
        if approved.id in self._approved:
            raise DuplicateEntityError(f"Approved document '{approved.id}' already exists")
        self._approved[approved.id] = approved
        self.publish_event(RepositoryEvent(
            repository_name="document",
            entity_id=approved.id,
            event_type="approved",
            payload={"title": approved.title},
        ))
        return approved.id

    def get_approved_document(self, approved_id: str) -> Optional[ApprovedDocument]:
        return self._approved.get(approved_id)

    # ---------- Base Repository ----------
    def get(self, entity_id: str) -> Optional[Dict[str, Any]]:
        if entity_id in self._drafts:
            return self._drafts[entity_id].to_dict()
        if entity_id in self._reviewed:
            return self._reviewed[entity_id].to_dict()
        if entity_id in self._approved:
            return self._approved[entity_id].to_dict()
        return None

    def store(self, obj: Dict[str, Any]) -> str:
        obj_type = obj.get("type")
        if obj_type == "draft":
            return self.store_draft(Draft(**obj))
        elif obj_type == "reviewed":
            return self.store_reviewed_document(ReviewedDocument(**obj))
        elif obj_type == "approved":
            return self.store_approved_document(ApprovedDocument(**obj))
        else:
            raise ValueError(f"Unknown document type: {obj_type}")

    def update(self, entity_id: str, changes: Dict[str, Any]) -> str:
        if entity_id in self._drafts:
            return self.update_draft(entity_id, changes)
        else:
            raise EntityNotFoundError(f"Entity '{entity_id}' not found")

    def search(self, query: Dict[str, Any]) -> List[Dict[str, Any]]:
        domain = query.get("domain")
        results = []
        for draft in self._drafts.values():
            if domain and draft.domain != domain:
                continue
            results.append(draft.to_dict())
        return results

    def delete(self, entity_id: str) -> bool:
        if entity_id in self._drafts:
            del self._drafts[entity_id]
            return True
        if entity_id in self._reviewed:
            del self._reviewed[entity_id]
            return True
        if entity_id in self._approved:
            del self._approved[entity_id]
            return True
        return False
