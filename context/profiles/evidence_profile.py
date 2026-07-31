"""
Context Profiles – define dimension requirements per evidence type.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Set
from enum import Enum


class DimensionRequirement(Enum):
    REQUIRED = "required"
    OPTIONAL = "optional"
    NOT_APPLICABLE = "not_applicable"


@dataclass
class EvidenceProfile:
    """
    Defines which context dimensions are required, optional, or not applicable
    for a given evidence type.
    """
    evidence_type: str
    dimensions: Dict[str, DimensionRequirement] = field(default_factory=dict)
    minimum_confidence: float = 0.70
    allow_inferred: bool = True

    def requires(self, dimension: str) -> bool:
        return self.dimensions.get(dimension) == DimensionRequirement.REQUIRED

    def allows(self, dimension: str) -> bool:
        return self.dimensions.get(dimension) != DimensionRequirement.NOT_APPLICABLE

    def is_optional(self, dimension: str) -> bool:
        return self.dimensions.get(dimension) == DimensionRequirement.OPTIONAL


# Predefined profiles
PROFILES = {
    "policy_document": EvidenceProfile(
        evidence_type="policy_document",
        dimensions={
            "jurisdictional": DimensionRequirement.REQUIRED,
            "institutional": DimensionRequirement.REQUIRED,
            "spatial": DimensionRequirement.OPTIONAL,
            "temporal": DimensionRequirement.REQUIRED,
            "operational": DimensionRequirement.NOT_APPLICABLE,
            "environmental": DimensionRequirement.OPTIONAL,
        }
    ),
    "project_report": EvidenceProfile(
        evidence_type="project_report",
        dimensions={
            "spatial": DimensionRequirement.REQUIRED,
            "temporal": DimensionRequirement.REQUIRED,
            "operational": DimensionRequirement.REQUIRED,
            "institutional": DimensionRequirement.REQUIRED,
            "jurisdictional": DimensionRequirement.OPTIONAL,
            "environmental": DimensionRequirement.OPTIONAL,
        }
    ),
    "satellite_observation": EvidenceProfile(
        evidence_type="satellite_observation",
        dimensions={
            "spatial": DimensionRequirement.REQUIRED,
            "temporal": DimensionRequirement.REQUIRED,
            "environmental": DimensionRequirement.REQUIRED,
            "operational": DimensionRequirement.NOT_APPLICABLE,
            "institutional": DimensionRequirement.NOT_APPLICABLE,
            "jurisdictional": DimensionRequirement.NOT_APPLICABLE,
        }
    ),
    "interview": EvidenceProfile(
        evidence_type="interview",
        dimensions={
            "spatial": DimensionRequirement.OPTIONAL,
            "temporal": DimensionRequirement.OPTIONAL,
            "institutional": DimensionRequirement.OPTIONAL,
            "jurisdictional": DimensionRequirement.OPTIONAL,
            "operational": DimensionRequirement.OPTIONAL,
            "environmental": DimensionRequirement.OPTIONAL,
        }
    ),
    "legal_case": EvidenceProfile(
        evidence_type="legal_case",
        dimensions={
            "jurisdictional": DimensionRequirement.REQUIRED,
            "temporal": DimensionRequirement.REQUIRED,
            "institutional": DimensionRequirement.REQUIRED,
            "spatial": DimensionRequirement.OPTIONAL,
            "operational": DimensionRequirement.OPTIONAL,
            "environmental": DimensionRequirement.NOT_APPLICABLE,
        }
    ),
}
