# repository/intelligence_memory/assessment_repository/models.py
from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional, Dict, Any, List
from enum import Enum

from ...foundation.models import BaseEntity


class AssessmentType(str, Enum):
    BASELINE = "baseline"
    RISK = "risk"
    CAPACITY = "capacity"
    IMPACT = "impact"
    VULNERABILITY = "vulnerability"
    NEEDS = "needs"


class AssessmentStatus(str, Enum):
    DRAFT = "draft"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    REVIEWED = "reviewed"
    APPROVED = "approved"


@dataclass
class AssessmentFramework(BaseEntity):
    """An assessment framework defining methodology and indicators."""
    name: str
    description: str
    domain: str
    framework_version: str = "1.0"
    indicators: List[str] = field(default_factory=list)
    scoring_rules: Dict[str, Any] = field(default_factory=dict)


@dataclass
class ScoringModel(BaseEntity):
    """A scoring model used in assessments."""
    name: str
    description: str
    weights: Dict[str, float] = field(default_factory=dict)
    thresholds: Dict[str, float] = field(default_factory=dict)


@dataclass
class AssessmentResult(BaseEntity):
    """A single assessment result."""
    indicator: str
    value: float
    unit: Optional[str] = None
    score: Optional[float] = None
    rating: Optional[str] = None
    confidence: Optional[float] = None
    # metadata is inherited from BaseEntity – do not redefine


@dataclass
class Assessment(BaseEntity):
    """A complete assessment with full governance and traceability."""
    title: str
    assessment_type: AssessmentType
    domain: str

    # Governance
    status: AssessmentStatus = AssessmentStatus.DRAFT

    # Framework & Methodology
    framework_id: Optional[str] = None
    framework_version: Optional[str] = None
    methodology: Optional[str] = None
    scoring_model_id: Optional[str] = None

    # Evidence traceability
    evidence_ids: List[str] = field(default_factory=list)

    # Decision & Strategy linking
    decision_id: Optional[str] = None
    strategy_id: Optional[str] = None

    # Spatial context
    jurisdiction: Optional[str] = None
    location: Optional[str] = None
    spatial_reference: Optional[Dict[str, Any]] = None

    # Temporal context
    assessment_period_start: Optional[datetime] = None
    assessment_period_end: Optional[datetime] = None
    assessed_at: Optional[datetime] = None

    # Governance metadata
    assessed_by: Optional[str] = None
    assumptions: List[str] = field(default_factory=list)
    limitations: List[str] = field(default_factory=list)

    # Results and outputs
    results: List[AssessmentResult] = field(default_factory=list)
    summary: Optional[str] = None
    recommendation_ids: List[str] = field(default_factory=list)  # from DecisionRepository
