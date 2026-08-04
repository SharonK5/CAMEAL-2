"""
CAMEAL Dynamic Execution Engine

Execution Plan

Immutable execution blueprint produced by the PipelineBuilder.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional
from uuid import uuid4


@dataclass(frozen=True, slots=True)
class ExecutionPlan:
    """
    Immutable execution blueprint.

    Defines WHAT should execute,
    not HOW it executes.
    """

    operation: str

    workflow_id: str

    workflow_version: str

    stages: List[str]

    dependencies: Dict[str, List[str]] = field(default_factory=dict)

    execution_mode: str = "sequential"

    timeout: Optional[int] = None

    retry_policy: Optional[Dict[str, Any]] = None

    metadata: Dict[str, Any] = field(default_factory=dict)

    plan_id: str = field(default_factory=lambda: str(uuid4()))

    created_at: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    @property
    def stage_count(self) -> int:
        return len(self.stages)

    def has_stage(self, stage: str) -> bool:
        return stage in self.stages
