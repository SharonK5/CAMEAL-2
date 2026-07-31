"""
CAMEAL Context Confidence Validator

Validates that the confidence score is a number between 0 and 1.
Does not require confidence; if missing, skip.
"""

from typing import Dict, Any, List, Optional
from .base_validator import BaseValidator
from .validation_report import ValidationIssue, ValidationSeverity


class ConfidenceValidator(BaseValidator):
    """
    Validates confidence compliance against CAMEAL thresholds.
    Only checks that the confidence_score field (if present) is a float in [0,1].
    The actual governance decision (autonomous/review/block) is handled by the ConfidenceDecisionGate.
    """

    name = "ConfidenceValidator"

    def __init__(self, thresholds: Optional[Dict[str, float]] = None, context_threshold: float = 0.70):
        super().__init__(name=self.name)
        self.thresholds = thresholds or {}
        self.context_threshold = context_threshold

    def validate(self, context: Dict[str, Any]) -> List[ValidationIssue]:
        issues = []

        # 1. Check overall confidence_score
        score = context.get("confidence_score")
        if score is None:
            # Confidence not computed yet; skip
            return issues

        if not isinstance(score, (int, float)):
            issues.append(
                ValidationIssue(
                    validator=self.name,
                    field="confidence_score",
                    message="Confidence score must be a number.",
                    severity=ValidationSeverity.ERROR,
                    code="CF-010"
                )
            )
        elif score < 0 or score > 1:
            issues.append(
                ValidationIssue(
                    validator=self.name,
                    field="confidence_score",
                    message=f"Confidence score {score} is outside [0,1] range.",
                    severity=ValidationSeverity.ERROR,
                    code="CF-020"
                )
            )
        # No threshold check here; the ConfidenceDecisionGate handles that.

        return issues
