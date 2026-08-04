"""
Evidence metadata.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True, frozen=True)
class EvidenceMetadata:

    confidence: float = 1.0

    authority: str | None = None

    ontology_class: str | None = None

    evidence_type: str | None = None

    jurisdiction: str | None = None

    institution: str | None = None

    temporal_scope: str | None = None

    spatial_scope: str | None = None

    operational_scope: str | None = None

    tags: tuple[str, ...] = ()

    attributes: dict[str, object] = field(
        default_factory=dict
    )
