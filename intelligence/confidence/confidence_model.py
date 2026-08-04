"""
CAMEAL Confidence Model

Defines the canonical data models for evidence confidence and trust.

Business logic belongs in:
    - confidence_engine.py
    - aggregation.py
    - *_confidence.py

This module only defines data structures.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List, Optional


# ============================================================
# Confidence Levels
# ============================================================

class ConfidenceLevel(str, Enum):
    VERY_LOW = "very_low"
    LOW = "low"
    MODERATE = "moderate"
    HIGH = "high"
    VERY_HIGH = "very_high"


# ============================================================
# Confidence Dimensions
# ============================================================

class ConfidenceDimension(str, Enum):
    SOURCE = "source"
    METHOD = "method"
    CONTEXT = "context"
    TEMPORAL = "temporal"
    VERIFICATION = "verification"
    GOVERNANCE = "governance"
    ANALYTICAL = "analytical"


# ============================================================
# Individual Dimension Result
# ============================================================

@dataclass(frozen=True)
class ConfidenceResult:
    """
    Result for a single confidence dimension.
    """

    dimension: ConfidenceDimension

    score: float

    level: ConfidenceLevel

    passed: bool

    explanation: str = ""

    strengths: List[str] = field(default_factory=list)

    weaknesses: List[str] = field(default_factory=list)

    metadata: Dict[str, object] = field(default_factory=dict)


# ============================================================
# Overall Evidence Trust
# ============================================================

@dataclass(frozen=True)
class EvidenceTrust:
    """
    Complete trust profile for an evidence object.
    """

    overall_score: float

    overall_level: ConfidenceLevel

    dimensions: Dict[
        ConfidenceDimension,
        ConfidenceResult
    ]

    explanation: str = ""

    recommendations: List[str] = field(default_factory=list)

    provenance_id: Optional[str] = None

    evidence_id: Optional[str] = None

    metadata: Dict[str, object] = field(default_factory=dict)


# ============================================================
# Confidence Explanation
# ============================================================

@dataclass(frozen=True)
class ConfidenceExplanation:
    """
    Human-readable explanation of confidence.
    """

    summary: str

    strongest_factors: List[str]

    weakest_factors: List[str]

    recommendations: List[str]


# ============================================================
# Aggregation Output
# ============================================================

@dataclass(frozen=True)
class AggregationResult:
    """
    Intermediate aggregation result.

    Produced by aggregation.py before final
    EvidenceTrust construction.
    """

    weighted_score: float

    weights: Dict[
        ConfidenceDimension,
        float
    ]

    dimension_scores: Dict[
        ConfidenceDimension,
        float
    ]


# ============================================================
# Calibration Result
# ============================================================

@dataclass(frozen=True)
class CalibrationResult:
    """
    Produced by confidence_calibrator.py.
    """

    original_score: float

    calibrated_score: float

    calibration_method: str

    calibration_version: str


# ============================================================
# Threshold Evaluation
# ============================================================

@dataclass(frozen=True)
class ThresholdEvaluation:
    """
    Threshold decision.
    """

    threshold: float

    score: float

    passed: bool

    reason: str
