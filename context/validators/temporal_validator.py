"""
CAMEAL Temporal Context Validator

Validates temporal context objects against CAMEAL temporal rules.

Responsibilities:
- Date/time validation
- Temporal range validation
- Temporal status validation
- Temporal consistency checks
- Expiry detection
"""

from datetime import datetime, timezone
from typing import Dict, Any, List

from .base_validator import BaseValidator
from .validation_report import ValidationIssue, ValidationSeverity


class TemporalValidator(BaseValidator):
    """
    Validates temporal context metadata.

    Expected temporal object:

    {
        "event_time": "2026-07-29T10:00:00Z",
        "valid_from": "2026-01-01",
        "valid_to": "2026-12-31",
        "temporal_type": "current",
        "granularity": "year"
    }
    """

    name = "TemporalValidator"

    VALID_TYPES = {
        "historical",
        "current",
        "forecast",
        "projected",
        "scenario"
    }

    VALID_GRANULARITY = {
        "second",
        "minute",
        "hour",
        "day",
        "week",
        "month",
        "quarter",
        "year",
        "decade"
    }

    def __init__(self, allow_future_current=False):
        self.allow_future_current = allow_future_current

    def validate(
        self,
        context: Dict[str, Any]
    ) -> List[ValidationIssue]:
        """
        Validate the temporal dimension within the full context.

        Args:
            context: The full context dictionary (including "temporal" key).

        Returns:
            List of ValidationIssue objects.
        """
        issues = []

        temporal = context.get("temporal")

        if not temporal:
            issues.append(
                ValidationIssue(
                    validator=self.name,
                    field="temporal",
                    message="Temporal context dimension is missing.",
                    severity=ValidationSeverity.ERROR,
                    code="TE-001"
                )
            )
            return issues

        # Run internal validators
        self._validate_type(temporal, issues)
        self._validate_granularity(temporal, issues)
        self._validate_dates(temporal, issues)
        self._validate_consistency(temporal, issues)
        self._validate_expiry(temporal, issues)

        return issues

    # ------------------------------------------------------------------
    # Internal validators
    # ------------------------------------------------------------------

    def _validate_type(
        self,
        temporal: Dict[str, Any],
        issues: List[ValidationIssue]
    ):
        temp_type = temporal.get("temporal_type")
        if temp_type and temp_type not in self.VALID_TYPES:
            issues.append(
                ValidationIssue(
                    validator=self.name,
                    field="temporal.temporal_type",
                    message=f"Invalid temporal_type: {temp_type}",
                    severity=ValidationSeverity.ERROR,
                    code="TE-010"
                )
            )

    def _validate_granularity(
        self,
        temporal: Dict[str, Any],
        issues: List[ValidationIssue]
    ):
        granularity = temporal.get("granularity")
        if granularity and granularity not in self.VALID_GRANULARITY:
            issues.append(
                ValidationIssue(
                    validator=self.name,
                    field="temporal.granularity",
                    message=f"Invalid temporal granularity: {granularity}",
                    severity=ValidationSeverity.ERROR,
                    code="TE-020"
                )
            )

    def _validate_dates(
        self,
        temporal: Dict[str, Any],
        issues: List[ValidationIssue]
    ):
        start = temporal.get("valid_from")
        end = temporal.get("valid_to")

        if start and end:
            try:
                start_date = datetime.fromisoformat(start)
                end_date = datetime.fromisoformat(end)
                if start_date > end_date:
                    issues.append(
                        ValidationIssue(
                            validator=self.name,
                            field="temporal.valid_from",
                            message="valid_from cannot be after valid_to",
                            severity=ValidationSeverity.ERROR,
                            code="TE-030"
                        )
                    )
            except ValueError:
                issues.append(
                    ValidationIssue(
                        validator=self.name,
                        field="temporal.valid_from",
                        message="Invalid temporal date format",
                        severity=ValidationSeverity.ERROR,
                        code="TE-031"
                    )
                )

    def _validate_consistency(
        self,
        temporal: Dict[str, Any],
        issues: List[ValidationIssue]
    ):
        temp_type = temporal.get("temporal_type")
        valid_from = temporal.get("valid_from")

        if temp_type == "historical" and valid_from and self._is_future(valid_from):
            issues.append(
                ValidationIssue(
                    validator=self.name,
                    field="temporal.valid_from",
                    message="Historical context cannot start in the future",
                    severity=ValidationSeverity.ERROR,
                    code="TE-040"
                )
            )

        if temp_type == "forecast" and valid_from and not self._is_future(valid_from):
            issues.append(
                ValidationIssue(
                    validator=self.name,
                    field="temporal.valid_from",
                    message="Forecast context begins in the past",
                    severity=ValidationSeverity.WARNING,
                    code="TE-041"
                )
            )

    def _validate_expiry(
        self,
        temporal: Dict[str, Any],
        issues: List[ValidationIssue]
    ):
        valid_to = temporal.get("valid_to")
        if valid_to:
            try:
                # Make expiry offset-aware (assume UTC if no timezone)
                expiry = datetime.fromisoformat(valid_to)
                if expiry.tzinfo is None:
                    expiry = expiry.replace(tzinfo=timezone.utc)
                if expiry < datetime.now(timezone.utc):
                    issues.append(
                        ValidationIssue(
                            validator=self.name,
                            field="temporal.valid_to",
                            message="Temporal context has expired",
                            severity=ValidationSeverity.WARNING,
                            code="TE-050"
                        )
                    )
            except ValueError:
                pass  # already caught in _validate_dates

    def _is_future(self, date_value: str) -> bool:
        try:
            date = datetime.fromisoformat(date_value)
            if date.tzinfo is None:
                date = date.replace(tzinfo=timezone.utc)
            return date > datetime.now(timezone.utc)
        except ValueError:
            return False
