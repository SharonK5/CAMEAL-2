"""
Standard ingestion result.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List


@dataclass(frozen=True)
class IngestionResult:
    """
    Immutable output produced by the ingestion engine.
    """

    success: bool

    ingestion_id: str

    evidence: List[Any]

    metadata: Dict[str, Any]

    warnings: List[str] = field(default_factory=list)

    errors: List[str] = field(default_factory=list)

    statistics: Dict[str, Any] = field(default_factory=dict)

    artifacts: Dict[str, Any] = field(default_factory=dict)

    provenance: Dict[str, Any] = field(default_factory=dict)
