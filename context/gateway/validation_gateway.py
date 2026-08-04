"""
context/gateway/validation_gateway.py

Validation Gateway – single entry point for context validation.
Returns an immutable ValidationResult that downstream components consume.
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Dict, Any, Optional
from uuid import uuid4

from ..validators.context_validator import ContextValidator
from ..validators.validation_report import ValidationReport, ValidationStatus


@dataclass(frozen=True)
class ValidationResult:
    """
    Immutable result produced by the Validation Gateway.
    """
    report: ValidationReport
    context_id: str
    validated_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    result_id: str = field(default_factory=lambda: str(uuid4()))

    @property
    def is_valid(self) -> bool:
        """True if the context can be persisted and used."""
        return self.report.is_valid()

    @property
    def quality_score(self) -> float:
        return self.report.confidence_score

    @property
    def status(self) -> ValidationStatus:
        return self.report.status

    def to_dict(self) -> Dict[str, Any]:
        return {
            "result_id": self.result_id,
            "context_id": self.context_id,
            "validated_at": self.validated_at,
            "valid": self.is_valid,
            "quality_score": self.quality_score,
            "status": self.status.value,
            "report": self.report.to_dict()
        }


class ValidationGateway:
    """
    Single entry point for all context validation.
    Encapsulates the validation pipeline and produces an immutable result.
    """

    def __init__(self, context_validator: ContextValidator):
        self._validator = context_validator

    def validate(self, context: Dict[str, Any]) -> ValidationResult:
        """
        Execute the validation pipeline and return an immutable result.

        Args:
            context: The enriched context dict.

        Returns:
            ValidationResult
        """
        report = self._validator.validate(context)
        return ValidationResult(
            report=report,
            context_id=context.get("context_id", "unknown")
        )
