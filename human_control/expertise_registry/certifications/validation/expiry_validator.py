"""
CAMEAL Certification Expiry Validator

Validates the temporal validity of expert certifications.

Responsibilities:
- Check issue dates
- Check expiry dates
- Detect expired credentials
- Support renewal workflows
- Produce explainable validation results

Does not:
- Verify issuer authenticity
- Verify document integrity
- Assign expert authority
"""

from datetime import datetime, date
from typing import Dict, Any, Optional

from .validation_result import ValidationResult


class ExpiryValidator:
    """
    Validates certificate lifecycle dates.
    """

    name = "expiry_validator"


    def __init__(
        self,
        grace_period_days: int = 0
    ):
        """
        Args:
            grace_period_days:
                Optional period after expiry where
                renewal may still be allowed.
        """

        self.grace_period_days = grace_period_days


    def validate(
        self,
        certificate: Dict[str, Any],
        reference_date: Optional[date] = None
    ) -> ValidationResult:
        """
        Validate certificate expiry status.

        Args:
            certificate:
                Certificate record.

            reference_date:
                Date used for evaluation.
                Defaults to today.

        Returns:
            ValidationResult
        """

        current_date = (
            reference_date
            or datetime.utcnow().date()
        )


        issued_date = self._parse_date(
            certificate.get("issued_date")
        )

        expiry_date = self._parse_date(
            certificate.get("expiry_date")
        )


        # Check issue date

        if issued_date and issued_date > current_date:

            return ValidationResult(
                validator=self.name,
                passed=False,
                severity="critical",
                message=(
                    "Certificate issue date "
                    "is in the future."
                ),
                evidence={
                    "issued_date": str(issued_date),
                    "reference_date": str(current_date)
                }
            )


        # No expiry means perpetual credential

        if not expiry_date:

            return ValidationResult(
                validator=self.name,
                passed=True,
                severity="none",
                message=(
                    "Certificate has no expiry date."
                ),
                evidence={
                    "status":
                        "active"
                }
            )


        # Active certificate

        if expiry_date >= current_date:

            remaining_days = (
                expiry_date - current_date
            ).days

            return ValidationResult(
                validator=self.name,
                passed=True,
                severity="none",
                message=(
                    "Certificate is valid."
                ),
                evidence={
                    "expiry_date":
                        str(expiry_date),

                    "remaining_days":
                        remaining_days
                }
            )


        # Expired certificate

        days_expired = (
            current_date - expiry_date
        ).days


        # Grace period handling

        if days_expired <= self.grace_period_days:

            return ValidationResult(
                validator=self.name,
                passed=False,
                severity="medium",
                message=(
                    "Certificate expired but "
                    "falls within renewal grace period."
                ),
                evidence={
                    "expiry_date":
                        str(expiry_date),

                    "days_expired":
                        days_expired,

                    "grace_period_days":
                        self.grace_period_days
                }
            )


        return ValidationResult(
            validator=self.name,
            passed=False,
            severity="high",
            message=(
                "Certificate has expired."
            ),
            evidence={
                "expiry_date":
                    str(expiry_date),

                "days_expired":
                    days_expired
            }
        )


    def _parse_date(
        self,
        value
    ) -> Optional[date]:
        """
        Convert date strings into date objects.
        """

        if not value:
            return None


        if isinstance(value, date):
            return value


        return datetime.fromisoformat(
            str(value)
        ).date()
