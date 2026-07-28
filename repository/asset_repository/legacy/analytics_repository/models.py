# repository/intelligence_memory/analytics_repository/models.py
from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional, Dict, Any, List
from enum import Enum

from ...foundation.models import BaseEntity


class AnalysisType(str, Enum):
    DESCRIPTIVE = "descriptive"
    DIAGNOSTIC = "diagnostic"
    PREDICTIVE = "predictive"
    PRESCRIPTIVE = "prescriptive"


class InsightStatus(str, Enum):
    GENERATED = "generated"
    REVIEWED = "reviewed"
    APPROVED = "approved"
    ARCHIVED = "archived"


@dataclass
class AnalysisResult(BaseEntity):
    """A typed, validated analysis result."""
    metric: str
    value: float
    unit: Optional[str] = None
    confidence: Optional[float] = None  # 0.0 – 1.0


@dataclass
class Analysis(BaseEntity):
    """An analytical output (descriptive, diagnostic, predictive, prescriptive)."""
    title: str
    analysis_type: AnalysisType
    domain: str
    description: Optional[str] = None

    # Input traceability
    evidence_ids: List[str] = field(default_factory=list)
    dataset_ids: List[str] = field(default_factory=list)
    model_id: Optional[str] = None
    model_version: Optional[str] = None
    framework_id: Optional[str] = None  # AssessmentFramework or EvaluationFramework
    query_id: Optional[str] = None  # from QueryHistoryRepository

    # Temporal context
    analysis_period_start: Optional[datetime] = None
    analysis_period_end: Optional[datetime] = None
    analyzed_at: Optional[datetime] = None  # execution timestamp
    generated_by: Optional[str] = None  # human or system identifier

    # Outputs
    results: List[AnalysisResult] = field(default_factory=list)
    summary: Optional[str] = None

    # Governance
    jurisdiction: Optional[str] = None
    location: Optional[str] = None

    # Assumptions and limitations
    assumptions: List[str] = field(default_factory=list)
    limitations: List[str] = field(default_factory=list)

    # Decision linking
    decision_id: Optional[str] = None
    strategy_id: Optional[str] = None

    # Metadata inherited from BaseEntity


@dataclass
class PredictionResult(BaseEntity):
    """A single prediction output with uncertainty."""
    analysis_id: str
    variable: str
    value: float
    unit: Optional[str] = None
    confidence_score: Optional[float] = None  # 0.0 – 1.0
    confidence_lower: Optional[float] = None
    confidence_upper: Optional[float] = None
    uncertainty: Optional[float] = None
    uncertainty_method: Optional[str] = None  # e.g., "monte_carlo", "bootstrap", "bayesian"
    scenario_id: Optional[str] = None

    # Metadata inherited from BaseEntity


@dataclass
class Scenario(BaseEntity):
    """A scenario, often produced by predictive or prescriptive analytics."""
    title: str
    description: str
    domain: str
    analysis_id: Optional[str] = None  # originating analysis
    model_id: Optional[str] = None     # model that produced the scenario
    assumptions: List[str] = field(default_factory=list)
    parameters: Dict[str, Any] = field(default_factory=dict)
    outcome: Optional[str] = None
    confidence: Optional[float] = None

    # Metadata inherited from BaseEntity


@dataclass
class Insight(BaseEntity):
    """A high-level insight derived from analytics, with governance lifecycle."""
    title: str
    description: str
    domain: str
    analysis_ids: List[str] = field(default_factory=list)  # can be multiple
    evidence_ids: List[str] = field(default_factory=list)
    recommendation_id: Optional[str] = None
    decision_id: Optional[str] = None
    confidence: Optional[float] = None
    actionable: bool = False
    status: InsightStatus = InsightStatus.GENERATED

    # Metadata inherited from BaseEntity
