"""
CAMEAL Environmental Context Validator
"""
from typing import Dict, Any, List
from .base_validator import BaseValidator
from .validation_report import ValidationIssue, ValidationSeverity

class EnvironmentalValidator(BaseValidator):
    name = "EnvironmentalValidator"
    REQUIRED_FIELDS = ["location", "observed_at"]
    REQUIRED_PROVENANCE = ["source"]
    ALLOWED_INDICATORS = ["rainfall", "temperature", "soil_moisture", "vegetation_index", "land_cover", "biodiversity", "water_availability"]

    def validate(self, context: Dict[str, Any]) -> List[ValidationIssue]:
        issues = []
        environmental = context.get("environmental")
        if not environmental:
            return issues  # optional dimension

        for field in self.REQUIRED_FIELDS:
            if field not in environmental:
                issues.append(ValidationIssue(
                    validator=self.name,
                    field=f"environmental.{field}",
                    message=f"Missing environmental field: {field}",
                    severity=ValidationSeverity.ERROR,
                    code="EN-010"
                ))
        # Add other checks
        return issues
