"""
Evidence quality assessment.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class EvidenceQuality:

    completeness: float = 1.0

    consistency: float = 1.0

    credibility: float = 1.0

    authority: float = 1.0

    freshness: float = 1.0

    relevance: float = 1.0

    overall_score: float = 1.0
