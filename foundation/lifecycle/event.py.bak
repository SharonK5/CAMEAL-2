"""
Foundation — Lifecycle Event
Lifecycle event emitted on transition.
"""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from uuid import UUID, uuid4
from typing import Optional, Any

@dataclass
class LifecycleEvent:
    """Lifecycle event emitted on transition."""
    event_type: str
    entity_id: UUID
    from_state: str
    to_state: str
    payload_schema: Optional[str] = None
    payload: dict = field(default_factory=dict)
    id: UUID = field(default_factory=uuid4)
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def to_dict(self) -> dict:
        """Convert to dictionary for serialization."""
        return {
            "id": str(self.id),
            "event_type": self.event_type,
            "entity_id": str(self.entity_id),
            "from_state": self.from_state,
            "to_state": self.to_state,
            "payload": self.payload,
            "timestamp": self.timestamp.isoformat(),
        }
