# repository/events/repository_events.py
"""
Base event class for repository lifecycle events.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional, Dict, Any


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
    timestamp: datetime = field(default_factory=datetime.now)
    payload: Optional[Dict[str, Any]] = None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "repository_name": self.repository_name,
            "entity_id": self.entity_id,
            "event_type": self.event_type,
            "timestamp": self.timestamp.isoformat(),
            "payload": self.payload,
        }
