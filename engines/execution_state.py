"""
Runtime execution state.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional
from uuid import uuid4


@dataclass(slots=True)
class ExecutionState:
    """
    Mutable runtime state.

    Tracks execution progress.
    """

    operation: str

    execution_id: str = field(default_factory=lambda: str(uuid4()))

    status: str = "CREATED"

    current_stage: Optional[str] = None

    completed_stages: List[str] = field(default_factory=list)

    failed_stages: List[str] = field(default_factory=list)

    skipped_stages: List[str] = field(default_factory=list)

    artifacts: Dict[str, Any] = field(default_factory=dict)

    events: List[str] = field(default_factory=list)

    warnings: List[str] = field(default_factory=list)

    errors: List[str] = field(default_factory=list)

    progress: float = 0.0

    started_at: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    updated_at: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    def set_stage(self, stage: str) -> None:
        self.current_stage = stage
        self.updated_at = datetime.now(timezone.utc)

    def complete_stage(self, stage: str) -> None:
        if stage not in self.completed_stages:
            self.completed_stages.append(stage)

        self.updated_at = datetime.now(timezone.utc)

    def fail_stage(self, stage: str, error: str) -> None:
        self.failed_stages.append(stage)
        self.errors.append(error)
        self.status = "FAILED"
        self.updated_at = datetime.now(timezone.utc)

    def add_artifact(self, name: str, value: Any) -> None:
        self.artifacts[name] = value

    def update_progress(self, completed: int, total: int) -> None:
        if total:
            self.progress = completed / total

        self.updated_at = datetime.now(timezone.utc)
