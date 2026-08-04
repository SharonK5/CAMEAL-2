"""
CAMEAL Context Schema

Canonical context representation shared across the platform.

This schema defines WHAT context is.
The context engine determines HOW context is extracted,
enriched, inferred, and validated.
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional
from uuid import uuid4


# ---------------------------------------------------------------------
# Individual Context Dimensions
# ---------------------------------------------------------------------

@dataclass
class SpatialContext:
    country: Optional[str] = None
    region: Optional[str] = None
    county: Optional[str] = None
    sub_county: Optional[str] = None
    ward: Optional[str] = None
    coordinates: Optional[Dict[str, float]] = None


@dataclass
class TemporalContext:
    observation_time: Optional[datetime] = None
    reporting_period: Optional[str] = None
    valid_from: Optional[datetime] = None
    valid_to: Optional[datetime] = None


@dataclass
class JurisdictionalContext:
    country: Optional[str] = None
    legal_frameworks: List[str] = field(default_factory=list)
    regulations: List[str] = field(default_factory=list)
    policy_level: Optional[str] = None


@dataclass
class InstitutionalContext:
    organization: Optional[str] = None
    department: Optional[str] = None
    responsible_actor: Optional[str] = None
    stakeholders: List[str] = field(default_factory=list)


@dataclass
class OperationalContext:
    programme: Optional[str] = None
    project: Optional[str] = None
    workflow: Optional[str] = None
    phase: Optional[str] = None


@dataclass
class EnvironmentalContext:
    ecosystem: Optional[str] = None
    climate_zone: Optional[str] = None
    land_use: Optional[str] = None
    hazard_types: List[str] = field(default_factory=list)


# ---------------------------------------------------------------------
# Aggregate Context
# ---------------------------------------------------------------------

@dataclass
class Context:

    id: str = field(
        default_factory=lambda: f"CTX-{uuid4().hex[:12]}"
    )

    spatial: SpatialContext = field(
        default_factory=SpatialContext
    )

    temporal: TemporalContext = field(
        default_factory=TemporalContext
    )

    jurisdictional: JurisdictionalContext = field(
        default_factory=JurisdictionalContext
    )

    institutional: InstitutionalContext = field(
        default_factory=InstitutionalContext
    )

    operational: OperationalContext = field(
        default_factory=OperationalContext
    )

    environmental: EnvironmentalContext = field(
        default_factory=EnvironmentalContext
    )

    provenance: Dict[str, Any] = field(
        default_factory=dict
    )

    metadata: Dict[str, Any] = field(
        default_factory=dict
    )

    created_at: datetime = field(
        default_factory=lambda:
        datetime.now(timezone.utc)
    )

    def validate(self) -> None:
        """
        Validate minimum context requirements.
        """

        if not any([
            self.spatial.country,
            self.temporal.observation_time,
            self.jurisdictional.country,
            self.institutional.organization,
            self.operational.programme,
            self.environmental.ecosystem,
        ]):
            raise ValueError(
                "Context must contain at least one populated dimension."
            )

    def completeness_score(self) -> float:
        """
        Simple completeness metric based on populated dimensions.
        """

        dimensions = [
            self.spatial,
            self.temporal,
            self.jurisdictional,
            self.institutional,
            self.operational,
            self.environmental,
        ]

        populated = sum(
            any(value is not None and value != [] and value != {}
                for value in vars(d).values())
            for d in dimensions
        )

        return populated / len(dimensions)

    def to_dict(self) -> Dict[str, Any]:
        """
        Serialize context to a dictionary.
        """

        return {
            "id": self.id,
            "spatial": vars(self.spatial),
            "temporal": {
                k: (
                    v.isoformat()
                    if isinstance(v, datetime)
                    else v
                )
                for k, v in vars(self.temporal).items()
            },
            "jurisdictional": vars(self.jurisdictional),
            "institutional": vars(self.institutional),
            "operational": vars(self.operational),
            "environmental": vars(self.environmental),
            "provenance": self.provenance,
            "metadata": self.metadata,
            "created_at": self.created_at.isoformat(),
        }
