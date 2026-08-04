from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, Optional


@dataclass
class IngestionRequest:
    """
    Immutable input request entering the ingestion runtime.

    This represents the source request only.
    Execution state belongs to ExecutionContext.
    """

    source_type: Optional[str] = None

    source: Optional[str] = None

    metadata: Dict[str, Any] = field(
        default_factory=dict
    )

    parameters: Dict[str, Any] = field(
        default_factory=dict
    )
