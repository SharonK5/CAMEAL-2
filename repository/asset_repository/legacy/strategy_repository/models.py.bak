# repository/decision_memory/strategy_repository/models.py
from dataclasses import dataclass, field
from typing import Optional, Dict, Any, List

from ...foundation.models import BaseEntity


@dataclass
class Framework(BaseEntity):
    """A strategic framework (e.g., Results Framework, Logical Framework)."""
    name: str
    description: str
    domain: str
    version: str = "1.0"
    components: List[Dict[str, Any]] = field(default_factory=list)


@dataclass
class Indicator(BaseEntity):
    """An indicator for measuring progress."""
    name: str
    description: str
    domain: str
    unit: Optional[str] = None
    baseline: Optional[float] = None
    target: Optional[float] = None
    data_source: Optional[str] = None


@dataclass
class TheoryOfChange(BaseEntity):
    """A theory of change (causal pathway)."""
    title: str
    description: str
    domain: str
    assumptions: List[str] = field(default_factory=list)
    pathways: List[Dict[str, Any]] = field(default_factory=list)  # nodes and edges


@dataclass
class Strategy(BaseEntity):
    """A strategy document with full governance traceability."""
    title: str
    description: str
    domain: str
    jurisdiction: Optional[str] = None
    location: Optional[str] = None

    # Frameworks and theories
    framework_id: Optional[str] = None
    theory_of_change_id: Optional[str] = None

    # Indicators
    indicator_ids: List[str] = field(default_factory=list)

    # Traceability
    evidence_ids: List[str] = field(default_factory=list)
    analysis_ids: List[str] = field(default_factory=list)
    assessment_ids: List[str] = field(default_factory=list)

    # Decision linking
    decision_id: Optional[str] = None

    # Governance
    assumptions: List[str] = field(default_factory=list)
    limitations: List[str] = field(default_factory=list)

    # Status and metadata
    status: str = "draft"  # draft, reviewed, approved, implemented
    approved_by: Optional[str] = None
    approved_at: Optional[str] = None
