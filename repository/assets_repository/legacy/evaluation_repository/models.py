# repository/learning_memory/evaluation_repository/models.py
from dataclasses import dataclass, field
from typing import Optional, Dict, Any, List

from ...foundation.models import BaseEntity


@dataclass
class EvaluationMetric(BaseEntity):
    """A metric used in an evaluation."""
    name: str
    description: str
    unit: Optional[str] = None
    baseline: Optional[float] = None
    target: Optional[float] = None


@dataclass
class LessonLearned(BaseEntity):
    """A lesson learned from an evaluation or implementation."""
    title: str
    description: str
    domain: str
    source_type: str  # e.g., "evaluation", "implementation", "monitoring"
    source_id: Optional[str] = None
    recommendations: List[str] = field(default_factory=list)  # recommendation IDs
    evidence_ids: List[str] = field(default_factory=list)
    tags: List[str] = field(default_factory=list)


@dataclass
class Recommendation(BaseEntity):
    """A recommendation that can be linked to evaluation, lessons, decisions."""
    title: str
    description: str
    domain: str
    confidence: Optional[float] = None
    evidence_ids: List[str] = field(default_factory=list)
    decision_id: Optional[str] = None
    status: str = "pending"  # pending, accepted, rejected, implemented


@dataclass
class Evaluation(BaseEntity):
    """An evaluation (process, outcome, impact, etc.)."""
    title: str
    description: str
    domain: str
    jurisdiction: Optional[str] = None
    location: Optional[str] = None

    # Type of evaluation
    evaluation_type: str = "outcome"  # process, outcome, impact, formative, summative

    # Temporal context
    evaluation_period_start: Optional[str] = None
    evaluation_period_end: Optional[str] = None

    # Metrics and results
    metrics: List[EvaluationMetric] = field(default_factory=list)
    results: Dict[str, Any] = field(default_factory=dict)  # key-value results

    # Governance
    conducted_by: Optional[str] = None
    conducted_at: Optional[str] = None
    status: str = "draft"  # draft, in_progress, completed, reviewed

    # Traceability
    strategy_id: Optional[str] = None
    decision_id: Optional[str] = None
    program_id: Optional[str] = None

    # Lessons and recommendations
    lesson_ids: List[str] = field(default_factory=list)
    recommendation_ids: List[str] = field(default_factory=list)
