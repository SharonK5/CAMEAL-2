"""
CAMEAL Governance Models

Shared data structures for governance decisions and review tasks.
"""

from enum import Enum
from dataclasses import dataclass, field
from typing import Dict, Any, Optional
from datetime import datetime, timezone
from uuid import uuid4


class GovernanceDecision(str, Enum):
    """Final governance decision for a context."""
    AUTONOMOUS = "AUTONOMOUS"
    REVIEW_RECOMMENDED = "REVIEW_RECOMMENDED"
    BLOCKED = "BLOCKED"


@dataclass
class GovernanceSignals:
    """Signals used by the governance decision engine."""
    confidence_score: float
    confidence_status: str
    lifecycle_stage: str
    validation_status: str
    conflicts: bool = False


@dataclass
class ReviewTask:
    """A review task for human adjudication."""
    review_id: str = field(default_factory=lambda: f"REV-{uuid4().hex[:12].upper()}")
    context_id: str = ""
    confidence: float = 0.0
    reason: str = ""
    factors: Dict[str, Any] = field(default_factory=dict)
    trigger: Dict[str, Any] = field(default_factory=dict)
    assigned_reviewer: Optional[str] = None
    status: str = "PENDING"  # PENDING, ASSIGNED, IN_PROGRESS, COMPLETED, REJECTED
    priority: str = "NORMAL"  # NORMAL, HIGH, URGENT, CRITICAL
    created_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    updated_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    adjudication: Optional[Dict[str, Any]] = None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "review_id": self.review_id,
            "context_id": self.context_id,
            "confidence": self.confidence,
            "reason": self.reason,
            "factors": self.factors,
            "trigger": self.trigger,
            "assigned_reviewer": self.assigned_reviewer,
            "status": self.status,
            "priority": self.priority,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
            "adjudication": self.adjudication,
        }
