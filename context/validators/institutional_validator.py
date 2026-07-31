"""
CAMEAL Institutional Context Validator
"""
from typing import Dict, Any, List
from .base_validator import BaseValidator
from .validation_report import ValidationIssue, ValidationSeverity

class InstitutionalValidator(BaseValidator):
    name = "InstitutionalValidator"
    REQUIRED_FIELDS = ["institution_id", "institution_name", "institution_type", "jurisdiction", "role", "provenance"]
    ALLOWED_TYPES = {"government", "ngo", "private_sector", "research", "community", "multilateral", "donor", "academic"}

    def __init__(self, registry=None, confidence_threshold: float = 0.85):
        self.registry = registry
        self.confidence_threshold = confidence_threshold

    def validate(self, context: Dict[str, Any]) -> List[ValidationIssue]:
        issues = []
        institutional = context.get("institutional")
        if not institutional:
            return issues

        for field in self.REQUIRED_FIELDS:
            if not institutional.get(field):
                issues.append(ValidationIssue(
                    validator=self.name,
                    field=f"institutional.{field}",
                    message=f"Missing required field: {field}",
                    severity=ValidationSeverity.ERROR,
                    code="IN-010"
                ))
        inst_type = institutional.get("institution_type")
        if inst_type and inst_type not in self.ALLOWED_TYPES:
            issues.append(ValidationIssue(
                validator=self.name,
                field="institutional.institution_type",
                message=f"Invalid institution type: {inst_type}",
                severity=ValidationSeverity.ERROR,
                code="IN-020"
            ))
        # Add registry check if needed
        return issues
