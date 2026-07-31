"""
CAMEAL Operational Context Validator
"""
from typing import Dict, Any, List
from .base_validator import BaseValidator
from .validation_report import ValidationIssue, ValidationSeverity

class OperationalValidator(BaseValidator):
    name = "OperationalValidator"
    REQUIRED_FIELDS = ["operation_type", "process", "status"]
    VALID_STATUSES = {"planned", "active", "completed", "suspended", "archived"}
    VALID_OPERATION_TYPES = {"monitoring", "evaluation", "implementation", "assessment", "reporting", "intervention", "learning"}

    def __init__(self, registry=None, confidence_threshold=0.70):
        self.registry = registry
        self.confidence_threshold = confidence_threshold

    def validate(self, context: Dict[str, Any]) -> List[ValidationIssue]:
        issues = []
        operational = context.get("operational")
        if not operational:
            return issues

        for field in self.REQUIRED_FIELDS:
            if field not in operational or operational[field] is None:
                issues.append(ValidationIssue(
                    validator=self.name,
                    field=f"operational.{field}",
                    message=f"Missing required operational field: {field}",
                    severity=ValidationSeverity.ERROR,
                    code="OP-010"
                ))
        op_type = operational.get("operation_type")
        if op_type and op_type not in self.VALID_OPERATION_TYPES:
            issues.append(ValidationIssue(
                validator=self.name,
                field="operational.operation_type",
                message=f"Invalid operation_type: {op_type}",
                severity=ValidationSeverity.ERROR,
                code="OP-020"
            ))
        status = operational.get("status")
        if status and status not in self.VALID_STATUSES:
            issues.append(ValidationIssue(
                validator=self.name,
                field="operational.status",
                message=f"Invalid operational status: {status}",
                severity=ValidationSeverity.ERROR,
                code="OP-030"
            ))
        # Add confidence/provenance checks if needed
        return issues
