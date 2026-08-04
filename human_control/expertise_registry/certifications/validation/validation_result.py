"""
CAMEAL Certification Validation Result Contract

Defines the standard output structure for all
credential validation operations.

Used by:
- expiry_validator.py
- issuer_validator.py
- authenticity_validator.py
- verification.py
- expert_assignment.py

Version:
1.0.0
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Dict, Any, Optional


@dataclass
class ValidationResult:
    """
    Standard validation outcome.

    A validation result should explain:
    - what was checked
    - whether it passed
    - severity of failure
    - supporting evidence
    """

    validator: str

    passed: bool

    severity: str

    message: str

    evidence: Dict[str, Any] = field(
        default_factory=dict
    )

    timestamp: datetime = field(
        default_factory=lambda:
        datetime.now(timezone.utc)
    )

    certificate_id: Optional[str] = None

    expert_id: Optional[str] = None


    def to_dict(self) -> Dict[str, Any]:
        """
        Convert validation result into
        audit-friendly dictionary format.
        """

        return {

            "validator":
                self.validator,

            "passed":
                self.passed,

            "severity":
                self.severity,

            "message":
                self.message,

            "evidence":
                self.evidence,

            "timestamp":
                self.timestamp.isoformat(),

            "certificate_id":
                self.certificate_id,

            "expert_id":
                self.expert_id
        }


    @property
    def status(self) -> str:
        """
        Human-readable validation status.
        """

        if self.passed:
            return "PASSED"

        return "FAILED"


    def is_blocking(self) -> bool:
        """
        Determines whether this result
        should prevent certification approval.
        """

        return (
            not self.passed
            and self.severity
            in [
                "critical",
                "high"
            ]
        )
