"""
Runtime Ingestion Context

Shared execution state passed through every ingestion stage.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional
from uuid import uuid4


@dataclass
class IngestionContext:
    """Mutable runtime context for an ingestion execution."""

    ingestion_id: str = field(default_factory=lambda: str(uuid4()))

    source: Optional[str] = None

    source_type: Optional[str] = None

    working_directory: Optional[Path] = None

    raw_content: Any = None

    parsed_content: Any = None

    metadata: Dict[str, Any] = field(default_factory=dict)

    evidence: List[Any] = field(default_factory=list)

    warnings: List[str] = field(default_factory=list)

    errors: List[str] = field(default_factory=list)

    artifacts: Dict[str, Any] = field(default_factory=dict)

    completed_stages: List[str] = field(default_factory=list)

    def add_warning(self, message: str) -> None:
        self.warnings.append(message)

    def add_error(self, message: str) -> None:
        self.errors.append(message)

    def mark_completed(self, stage: str) -> None:
        self.completed_stages.append(stage)
