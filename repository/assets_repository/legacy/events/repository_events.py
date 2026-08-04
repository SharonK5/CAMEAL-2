# repository/foundation/events/repository_events.py
"""
Base event class and concrete event types for repository lifecycle events.
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Optional, Dict, Any


def utc_now() -> datetime:
    """Return timezone-aware UTC timestamp."""
    return datetime.now(timezone.utc)


@dataclass
class RepositoryEvent:
    """
    Base event for all repository lifecycle events.

    Attributes:
        repository_name: The name of the repository that emitted the event.
        entity_id: The identifier of the affected entity.
        event_type: The type of event (created, updated, deleted, validated, etc.).
        timestamp: When the event occurred.
        payload: Optional additional data.
    """

    repository_name: str
    entity_id: str
    event_type: str
    timestamp: datetime = field(default_factory=utc_now)
    payload: Optional[Dict[str, Any]] = None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "repository_name": self.repository_name,
            "entity_id": self.entity_id,
            "event_type": self.event_type,
            "timestamp": self.timestamp.isoformat(),
            "payload": self.payload,
        }


# ---------- Concrete Event Types ----------

@dataclass
class RawDocumentCreated(RepositoryEvent):
    repository_name: str = "raw"
    event_type: str = "created"


@dataclass
class EvidenceValidated(RepositoryEvent):
    repository_name: str = "evidence"
    event_type: str = "validated"


@dataclass
class KnowledgeUpdated(RepositoryEvent):
    repository_name: str = "knowledge"
    event_type: str = "updated"


@dataclass
class DecisionApproved(RepositoryEvent):
    repository_name: str = "decision"
    event_type: str = "approved"


@dataclass
class EvaluationCompleted(RepositoryEvent):
    repository_name: str = "evaluation"
    event_type: str = "completed"


@dataclass
class LearningUpdated(RepositoryEvent):
    repository_name: str = "learning"
    event_type: str = "updated"
