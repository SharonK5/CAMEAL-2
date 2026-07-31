"""
Context Snapshot – immutable versioned context.
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Dict, Any, Optional
from uuid import uuid4


@dataclass(frozen=True)
class ContextSnapshot:
    context_id: str
    context: Dict[str, Any]
    snapshot_id: str = field(default_factory=lambda: str(uuid4()))
    created_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    version: str = "1.0.0"
    parent_snapshot_id: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)
    checksum: Optional[str] = None  # Optional for integrity

    def to_dict(self) -> Dict[str, Any]:
        return {
            "snapshot_id": self.snapshot_id,
            "context_id": self.context_id,
            "context": self.context,
            "created_at": self.created_at,
            "version": self.version,
            "parent_snapshot_id": self.parent_snapshot_id,
            "metadata": self.metadata,
            "checksum": self.checksum,
        }
