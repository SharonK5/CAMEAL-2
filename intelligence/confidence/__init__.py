"""
CAMEAL Confidence Framework

Provides evidence confidence assessment for the CAMEAL platform.

The confidence framework evaluates evidence trust across multiple
dimensions:

- Source Confidence
- Method Confidence
- Context Confidence
- Temporal Confidence
- Verification Confidence
- Governance Confidence
- Analytical Confidence

The package exposes the public confidence engine and core models.
"""

from .confidence_engine import ConfidenceEngine
from .confidence_model import (
    ConfidenceResult,
    ConfidenceDimension,
    EvidenceTrust,
)
from .confidence_thresholds import ConfidenceThresholds
from .confidence_weights import ConfidenceWeights

__all__ = [
    "ConfidenceEngine",
    "ConfidenceResult",
    "ConfidenceDimension",
    "EvidenceTrust",
    "ConfidenceThresholds",
    "ConfidenceWeights",
]

__version__ = "1.0.0"
