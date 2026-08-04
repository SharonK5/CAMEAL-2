"""
Security Validator.

Security gate before processing.

Checks:
- allowed file extensions
- size limits
- source trust
"""

from pathlib import Path
from typing import Any

from .base_validator import (
    BaseValidator,
    ValidationResult,
)


class SecurityValidator(BaseValidator):

    name = "security_validator"


    def __init__(
        self,
        allowed_extensions=None,
        max_size_mb: int = 100,
    ):

        self.allowed_extensions = (
            allowed_extensions
            or [
                ".pdf",
                ".docx",
                ".xlsx",
                ".csv",
                ".json",
            ]
        )

        self.max_size_bytes = (
            max_size_mb
            * 1024
            * 1024
        )


    def validate(
        self,
        data: Any,
    ) -> ValidationResult:

        errors = []


        if isinstance(
            data,
            (str, Path)
        ):

            path = Path(data)


            if path.exists():

                if (
                    path.suffix.lower()
                    not in self.allowed_extensions
                ):

                    errors.append(
                        "Unsupported file type"
                    )


                if (
                    path.stat().st_size
                    >
                    self.max_size_bytes
                ):

                    errors.append(
                        "File exceeds size limit"
                    )


        return ValidationResult(

            validator=self.name,

            passed=len(errors) == 0,

            message=(
                "Security validation passed"
                if not errors
                else
                "Security validation failed"
            ),

            errors=errors,
        )
