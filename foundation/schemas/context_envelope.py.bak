"""
Contract — ContextEnvelope
Immutable container for spatial, temporal, jurisdictional, institutional context.
INV-007: No epistemic object without ContextEnvelope.
"""
from dataclasses import dataclass, field
from typing import Optional, Dict, Any
from datetime import datetime, timezone
from uuid import UUID, uuid4

@dataclass
class SpatialContext:
    """Spatial context information."""
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    region: Optional[str] = None
    country: Optional[str] = None
    administrative_area: Optional[str] = None

@dataclass
class TemporalContext:
    """Temporal context information."""
    valid_from: Optional[datetime] = None
    valid_until: Optional[datetime] = None
    observed_at: Optional[datetime] = None
    timezone: str = "UTC"

@dataclass
class JurisdictionalContext:
    """Jurisdictional context information."""
    jurisdiction: str = ""
    applicable_laws: list = field(default_factory=list)
    regulatory_framework: str = ""

@dataclass
class InstitutionalContext:
    """Institutional context information."""
    organization: str = ""
    department: str = ""
    project_id: Optional[str] = None
    domain: str = ""

@dataclass
class ContextEnvelope:
    """
    Immutable container for all context types.
    INV-007: No epistemic object without a resolved ContextEnvelope.
    """
    id: UUID = field(default_factory=uuid4)
    spatial: SpatialContext = field(default_factory=SpatialContext)
    temporal: TemporalContext = field(default_factory=TemporalContext)
    jurisdictional: JurisdictionalContext = field(default_factory=JurisdictionalContext)
    institutional: InstitutionalContext = field(default_factory=InstitutionalContext)
    metadata: Dict[str, Any] = field(default_factory=dict)
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def is_complete(self) -> bool:
        """Check if the context envelope is complete."""
        # At minimum, need some context
        return (
            self.spatial.region is not None or
            self.temporal.valid_from is not None or
            self.jurisdictional.jurisdiction != "" or
            self.institutional.organization != ""
        )

    def merge(self, other: 'ContextEnvelope') -> 'ContextEnvelope':
        """Merge two context envelopes (immutable)."""
        return ContextEnvelope(
            spatial=SpatialContext(
                latitude=other.spatial.latitude or self.spatial.latitude,
                longitude=other.spatial.longitude or self.spatial.longitude,
                region=other.spatial.region or self.spatial.region,
                country=other.spatial.country or self.spatial.country,
                administrative_area=other.spatial.administrative_area or self.spatial.administrative_area,
            ),
            temporal=TemporalContext(
                valid_from=other.temporal.valid_from or self.temporal.valid_from,
                valid_until=other.temporal.valid_until or self.temporal.valid_until,
                observed_at=other.temporal.observed_at or self.temporal.observed_at,
                timezone=other.temporal.timezone or self.temporal.timezone,
            ),
            jurisdictional=JurisdictionalContext(
                jurisdiction=other.jurisdictional.jurisdiction or self.jurisdictional.jurisdiction,
                applicable_laws=list(set(self.jurisdictional.applicable_laws + other.jurisdictional.applicable_laws)),
                regulatory_framework=other.jurisdictional.regulatory_framework or self.jurisdictional.regulatory_framework,
            ),
            institutional=InstitutionalContext(
                organization=other.institutional.organization or self.institutional.organization,
                department=other.institutional.department or self.institutional.department,
                project_id=other.institutional.project_id or self.institutional.project_id,
                domain=other.institutional.domain or self.institutional.domain,
            ),
            metadata={**self.metadata, **other.metadata},
        )
