"""
Confidence data models.
"""

from dataclasses import dataclass, field
from typing import Dict, Optional, List, Any


@dataclass
class ConfidencePolicy:
    """Structured confidence policy loaded from governance/policies/confidence.yaml."""
    dimension_weights: Dict[str, float]
    stage_thresholds: Dict[str, float]
    confidence_bands: Dict[str, float]
    formula_coefficients: Dict[str, float]   # for internal dimension fusion
    default_confidence: float
    max_hierarchy_depth: int
    version: str
    checksum: str
    profiles: Optional[Dict[str, Dict[str, float]]] = None

    @classmethod
    def from_dict(cls, data: Dict[str, Any], version: str = "1.0.0", checksum: str = "") -> "ConfidencePolicy":
        return cls(
            dimension_weights=data.get("dimension_weights", {}),
            stage_thresholds=data.get("stage_thresholds", {}),
            confidence_bands=data.get("confidence_bands", {}),
            formula_coefficients=data.get("formula_coefficients", {}),
            default_confidence=data.get("default_confidence", 0.5),
            max_hierarchy_depth=data.get("max_hierarchy_depth", 4),
            version=version,
            checksum=checksum,
            profiles=data.get("profiles", {}),
        )
