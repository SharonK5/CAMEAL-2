# repository/decision_memory/decision_repository/models.py
from dataclasses import dataclass, field
from typing import Optional, Dict, Any, List

from ...foundation.models import BaseEntity


@dataclass
class DecisionLog(BaseEntity):
    """An audit log entry for a decision."""
    decision_id: str
    event: str  # e.g., "created", "updated", "approved", "rejected"
    actor: str
    timestamp: str
    details: Dict[str, Any] = field(default_factory=dict)


@dataclass
class Assumption(BaseEntity):
    """An assumption underlying a decision."""
    description: str
    confidence: Optional[float] = None  # 0.0 – 1.0


@dataclass
class Approval(BaseEntity):
    """An approval record for a decision."""
    approver: str
    status: str  # pending, approved, rejected
    date: Optional[str] = None
    comments: Optional[str] = None


@dataclass
class Outcome(BaseEntity):
    """An outcome of a decision."""
    description: str
    achieved: bool = False
    measured_on: Optional[str] = None
    value: Optional[float] = None
    unit: Optional[str] = None


@dataclass
class Scenario(BaseEntity):
    """A decision scenario (alternative option)."""
    title: str
    description: str
    evidence_ids: List[str] = field(default_factory=list)
    analysis_ids: List[str] = field(default_factory=list)
    assumptions: List[str] = field(default_factory=list)
    pros: List[str] = field(default_factory=list)
    cons: List[str] = field(default_factory=list)
    risk_rating: Optional[str] = None  # low, medium, high


@dataclass
class Recommendation(BaseEntity):
    """A recommendation that may lead to a decision."""
    title: str
    description: str
    scenario_ids: List[str] = field(default_factory=list)
    confidence: Optional[float] = None  # 0.0 – 1.0
    evidence_ids: List[str] = field(default_factory=list)
    analysis_ids: List[str] = field(default_factory=list)
    approved_by: Optional[str] = None
    approved_at: Optional[str] = None


@dataclass
class Decision(BaseEntity):
    """A decision with full governance traceability."""
    question: str
    domain: str
    jurisdiction: Optional[str] = None
    location: Optional[str] = None

    # Options and selection
    scenario_ids: List[str] = field(default_factory=list)
    selected_scenario_id: Optional[str] = None

    # Traceability
    evidence_ids: List[str] = field(default_factory=list)
    analysis_ids: List[str] = field(default_factory=list)
    strategy_id: Optional[str] = None
    recommendation_id: Optional[str] = None

    # Governance
    approvals: List[Approval] = field(default_factory=list)
    assumptions: List[Assumption] = field(default_factory=list)
    outcomes: List[Outcome] = field(default_factory=list)

    # Status
    status: str = "draft"  # draft, under_review, approved, rejected, implemented
    approved_by: Optional[str] = None
    approved_at: Optional[str] = None

    # Audit
    logs: List[DecisionLog] = field(default_factory=list)
