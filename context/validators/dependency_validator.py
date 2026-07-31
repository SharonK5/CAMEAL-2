"""
CAMEAL Context Dependency Validator

Validates dependency relationships between context dimensions.

Responsibilities:
- Verify required context dimensions exist
- Verify dependent dimensions are available
- Detect missing prerequisite context

Does NOT:
- infer missing context
- enrich context
- modify context objects
"""

from typing import Dict, List, Any

from .base_validator import BaseValidator
from .validation_report import ValidationIssue, ValidationSeverity


class DependencyValidator(BaseValidator):
    """
    Validates dependencies between CAMEAL context dimensions.
    """

    name = "DependencyValidator"

    DEFAULT_DEPENDENCIES = {
        "spatial": [],
        "temporal": [],
        "jurisdictional": ["spatial"],
        "institutional": ["jurisdictional"],
        "operational": ["institutional", "jurisdictional"],
        "environmental": ["spatial", "temporal"],
    }

    def __init__(self, dependency_map: Dict[str, List[str]] = None):
        self.dependencies = dependency_map or self.DEFAULT_DEPENDENCIES

    def validate(self, context: Dict[str, Any]) -> List[ValidationIssue]:
        """
        Validate context dependencies.

        Args:
            context: Full context object.

        Returns:
            List of ValidationIssue objects.
        """
        issues = []

        for dimension, required_deps in self.dependencies.items():
            if dimension not in context:
                continue

            for dependency in required_deps:
                if not self._has_value(context, dependency):
                    issues.append(
                        ValidationIssue(
                            validator=self.name,
                            field=dimension,
                            message=f"{dimension} requires '{dependency}' context",
                            severity=ValidationSeverity.ERROR,
                            code="DP-010"
                        )
                    )

        return issues

    def _has_value(self, context: Dict[str, Any], dimension: str) -> bool:
        """Check if a dimension exists and contains usable data."""
        value = context.get(dimension)
        if value is None:
            return False
        if isinstance(value, str):
            return bool(value.strip())
        if isinstance(value, dict):
            return bool(value)
        if isinstance(value, list):
            return bool(value)
        return True
