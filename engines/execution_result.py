"""
Execution result returned by the engine.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional


@dataclass(frozen=True, slots=True)
class ExecutionResult:
    """
    Immutable execution outcome.
    """

    execution_id: str

    operation: str

    success: bool

    output: Any = None

    confidence: Optional[float] = None

    governance_decision: Optional[Any] = None

    explanation: Optional[Any] = None

    provenance: Optional[Any] = None

    metrics: Dict[str, Any] = field(default_factory=dict)

    warnings: List[str] = field(default_factory=list)

    errors: List[str] = field(default_factory=list)

    completed_at: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    @property
    def has_errors(self) -> bool:
        return bool(self.errors)

    @property
    def has_warnings(self) -> bool:
        return bool(self.warnings)

    @classmethod
    def success_result(
        cls,
        execution_id: str,
        operation: str,
        output: Any,
        **kwargs
    ) -> "ExecutionResult":

        return cls(
            execution_id=execution_id,
            operation=operation,
            success=True,
            output=output,
            **kwargs
        )

    @classmethod
    def failure_result(
        cls,
        execution_id: str,
        operation: str,
        errors: List[str],
        **kwargs
    ) -> "ExecutionResult":

        return cls(
            execution_id=execution_id,
            operation=operation,
            success=False,
            errors=errors,
            **kwargs
        )
