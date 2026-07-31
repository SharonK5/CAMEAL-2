"""
jurisdictional_validator.py – validates jurisdictional context.
"""
from typing import Dict, Any, List
from .base_validator import BaseValidator
from .validation_report import ValidationIssue, ValidationSeverity

class JurisdictionalValidator(BaseValidator):
    name = "JurisdictionalValidator"
    REQUIRED_FIELDS = ["country", "level", "name"]
    VALID_LEVELS = ["global", "regional", "national", "county", "district", "municipality", "community", "institutional"]

    def __init__(self, registry=None):
        self.registry = registry or {}

    def validate(self, context: Dict[str, Any]) -> List[ValidationIssue]:
        issues = []
        jurisdiction = context.get("jurisdictional")
        if not jurisdiction:
            return issues  # No error; completeness validator handles required/optional

        for field in self.REQUIRED_FIELDS:
            if not jurisdiction.get(field):
                issues.append(ValidationIssue(
                    validator=self.name,
                    field=f"jurisdictional.{field}",
                    message=f"Missing required jurisdiction field: {field}",
                    severity=ValidationSeverity.ERROR,
                    code="JU-010"
                ))
        level = jurisdiction.get("level")
        if level and level not in self.VALID_LEVELS:
            issues.append(ValidationIssue(
                validator=self.name,
                field="jurisdictional.level",
                message=f"Invalid jurisdiction level: {level}",
                severity=ValidationSeverity.ERROR,
                code="JU-020"
            ))
        # Add registry check if needed
        return issues
