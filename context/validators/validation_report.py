"""
CAMEAL Context Validation Report

Produces structured validation results for context objects.
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Dict, List, Any, Optional
from enum import Enum
from uuid import uuid4


class ValidationStatus(Enum):
    """
    Overall validation state.
    """

    PASSED = "PASSED"
    WARNING = "WARNING"
    FAILED = "FAILED"
    BLOCKED = "BLOCKED"


class ValidationSeverity(Enum):
    """
    Severity classification.
    """

    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


@dataclass
class ValidationIssue:
    """
    Individual validation finding.
    """

    validator: str
    field: str
    message: str
    severity: ValidationSeverity
    code: Optional[str] = None
    remediation: Optional[str] = None


@dataclass
class ValidationMetric:
    """
    Quantitative validation measurements.
    """

    name: str
    value: Any
    description: Optional[str] = None


@dataclass
class ValidationReport:
    """
    Complete context validation report.
    """

    context_id: str

    status: ValidationStatus = ValidationStatus.PASSED

    registry_version: Optional[str] = None

    validated_at: str = field(
        default_factory=lambda:
        datetime.now(timezone.utc).isoformat()
    )

    report_id: str = field(
        default_factory=lambda:
        str(uuid4())
    )

    validators_run: List[str] = field(
        default_factory=list
    )

    issues: List[ValidationIssue] = field(
        default_factory=list
    )

    metrics: List[ValidationMetric] = field(
        default_factory=list
    )

    confidence_score: float = 1.0

    metadata: Dict[str, Any] = field(
        default_factory=dict
    )

    # ------------------------------------------------------------------
    # Convenience properties
    # ------------------------------------------------------------------

    @property
    def errors(self) -> List[ValidationIssue]:
        """Get all error and critical issues."""
        return [i for i in self.issues if i.severity in (ValidationSeverity.ERROR, ValidationSeverity.CRITICAL)]

    @property
    def warnings(self) -> List[ValidationIssue]:
        """Get all warning issues."""
        return [i for i in self.issues if i.severity == ValidationSeverity.WARNING]

    @property
    def info(self) -> List[ValidationIssue]:
        """Get all info issues."""
        return [i for i in self.issues if i.severity == ValidationSeverity.INFO]

    # ------------------------------------------------------------------
    # Methods
    # ------------------------------------------------------------------

    def add_validator(self, validator_name: str):
        """
        Register executed validator.
        """
        self.validators_run.append(validator_name)

    def add_issue(
        self,
        issue: ValidationIssue
    ):
        """
        Add validation finding and update status.
        """
        self.issues.append(issue)

        if issue.severity in (
            ValidationSeverity.CRITICAL,
            ValidationSeverity.ERROR
        ):
            self.status = ValidationStatus.FAILED

        elif issue.severity == ValidationSeverity.WARNING:
            if self.status != ValidationStatus.FAILED:
                self.status = ValidationStatus.WARNING

    def add_metric(
        self,
        name: str,
        value: Any,
        description: Optional[str] = None
    ):
        self.metrics.append(
            ValidationMetric(
                name=name,
                value=value,
                description=description
            )
        )

    def is_valid(self) -> bool:
        """
        Determines whether context can proceed.
        """
        return self.status in (
            ValidationStatus.PASSED,
            ValidationStatus.WARNING
        )

    def requires_human_review(self) -> bool:
        """
        Determines whether HITL escalation is required.
        """
        return any(
            issue.severity in (
                ValidationSeverity.CRITICAL,
                ValidationSeverity.ERROR
            )
            for issue in self.issues
        )

    def summary(self) -> Dict[str, Any]:
        """
        Lightweight report summary.
        """
        return {
            "report_id": self.report_id,
            "context_id": self.context_id,
            "status": self.status.value,
            "confidence_score": self.confidence_score,
            "validators_run": len(self.validators_run),
            "issues": len(self.issues),
            "requires_human_review": self.requires_human_review(),
            "validated_at": self.validated_at
        }

    def to_dict(self) -> Dict[str, Any]:
        """
        Serialize report.
        """
        return {
            "report_id": self.report_id,
            "context_id": self.context_id,
            "status": self.status.value,
            "registry_version": self.registry_version,
            "validated_at": self.validated_at,
            "validators_run": self.validators_run,
            "confidence_score": self.confidence_score,
            "issues": [
                {
                    "validator": i.validator,
                    "field": i.field,
                    "message": i.message,
                    "severity": i.severity.value,
                    "code": i.code,
                    "remediation": i.remediation
                }
                for i in self.issues
            ],
            "metrics": [
                {
                    "name": m.name,
                    "value": m.value,
                    "description": m.description
                }
                for m in self.metrics
            ],
            "metadata": self.metadata
        }
