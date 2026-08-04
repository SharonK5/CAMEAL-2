"""
Context Validation Engine

Validates resolved context objects against:
- Context Registry definitions
- Context schemas
- Validation rules
- Quality thresholds
- Provenance requirements
"""

from dataclasses import dataclass
from typing import Dict, List, Any, Optional


@dataclass
class ValidationResult:
    valid: bool
    errors: List[str]
    warnings: List[str]
    score: float


class ContextValidator:
    """
    Validates CAMEAL Context Objects.
    """

    REQUIRED_DIMENSIONS = [
        "spatial",
        "temporal",
        "jurisdictional",
        "institutional",
        "operational",
    ]

    def __init__(
        self,
        registry=None,          # now optional
        schema_validator=None,
        threshold_config=None
    ):
        self.registry = registry
        self.schema_validator = schema_validator
        self.threshold_config = threshold_config

    def validate(
        self,
        context: Dict[str, Any]
    ) -> ValidationResult:
        errors = []
        warnings = []

        self._validate_required_dimensions(context, errors)
        self._validate_schema(context, errors)
        self._validate_values(context, errors)
        self._validate_provenance(context, warnings)

        score = self._calculate_quality_score(context, errors)

        return ValidationResult(
            valid=len(errors) == 0,
            errors=errors,
            warnings=warnings,
            score=score
        )

    def _validate_required_dimensions(self, context, errors):
        for dimension in self.REQUIRED_DIMENSIONS:
            if dimension not in context:
                errors.append(f"Missing mandatory context dimension: {dimension}")

    def _validate_schema(self, context, errors):
        if self.schema_validator:
            result = self.schema_validator.validate(context)
            if not result.valid:
                errors.extend(result.errors)

    def _validate_values(self, context, errors):
        # Skip value validation if no registry is provided
        if self.registry is None:
            return
        for dimension, value in context.items():
            if not self.registry.exists(dimension):
                errors.append(f"Unknown context dimension: {dimension}")

    def _validate_provenance(self, context, warnings):
        if "provenance" not in context:
            warnings.append("Context provenance missing")

    def _calculate_quality_score(self, context, errors):
        score = 1.0
        score -= (len(errors) * 0.1)
        return max(score, 0.0)
