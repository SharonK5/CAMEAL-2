"""
CAMEAL Context Schema Validator

Responsible for validating the structural format of context objects.
Does NOT validate semantic correctness of values.

Example:
    spatial.county = "Kakamega"

Schema validator checks:
    - Is spatial present?
    - Is county a string?

Registry validator checks:
    - Is Kakamega an allowed county?
"""

from typing import Any, Dict, List
from jsonschema import Draft202012Validator, ValidationError

from .base_validator import BaseValidator
from .validation_report import ValidationIssue, ValidationSeverity


class SchemaValidator(BaseValidator):
    """
    Validates context objects against JSON schemas.
    """

    name = "SchemaValidator"

    def __init__(self, schema: Dict[str, Any]):
        self.schema = schema
        self.validator = Draft202012Validator(schema)

    def validate(self, context: Dict[str, Any]) -> List[ValidationIssue]:
        """
        Validate context structure.

        Args:
            context: The full context object.

        Returns:
            List of ValidationIssue objects.
        """
        issues = []

        # Use the validator to iterate errors
        for error in self.validator.iter_errors(context):
            # Build a readable path
            path = ".".join(str(p) for p in error.absolute_path) or "root"

            issues.append(
                ValidationIssue(
                    validator=self.name,
                    field=path,
                    message=error.message,
                    severity=ValidationSeverity.ERROR,
                    code=f"SC-{self._error_code(error.validator)}"
                )
            )

        return issues

    @staticmethod
    def _error_code(validator_name: str) -> str:
        """Map JSON Schema validator names to error codes."""
        mapping = {
            "required": "010",
            "type": "020",
            "properties": "030",
            "additionalProperties": "040",
            "minItems": "050",
            "maxItems": "051",
            "minLength": "060",
            "maxLength": "061",
            "pattern": "070",
            "enum": "080",
            "const": "090",
            "anyOf": "100",
            "allOf": "110",
            "oneOf": "120",
            "not": "130",
        }
        return mapping.get(validator_name, "999")
