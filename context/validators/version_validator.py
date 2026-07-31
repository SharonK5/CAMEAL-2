"""
CAMEAL Context Version Validator

Validates compatibility between context objects and the active
CAMEAL context registry/schema/ontology versions.

Responsibilities:
- Validate registry version compatibility
- Validate schema version compatibility
- Validate ontology compatibility
- Detect deprecated context versions
- Prevent incompatible context ingestion

Non-responsibilities:
- Version migration
- Version transformation
- Data enrichment
"""

from typing import Dict, Any, List, Optional
from packaging import version

from .base_validator import BaseValidator
from .validation_report import ValidationIssue, ValidationSeverity


class VersionValidator(BaseValidator):
    """
    Validates context object versions against active CAMEAL versions.
    """

    name = "VersionValidator"

    def __init__(
        self,
        current_registry_version: str = "1.0.0",
        current_schema_version: str = "1.0.0",
        current_ontology_version: str = "1.0.0",
        minimum_supported_version: str = "1.0.0",
    ):
        self.current_registry_version = current_registry_version
        self.current_schema_version = current_schema_version
        self.current_ontology_version = current_ontology_version
        self.minimum_supported_version = minimum_supported_version

    def validate(self, context: Dict[str, Any]) -> List[ValidationIssue]:
        """
        Validate version metadata.

        Args:
            context: Full context object.

        Returns:
            List of ValidationIssue objects.
        """
        issues = []

        metadata = context.get("metadata", {})

        # Check each version field
        version_checks = [
            ("registry_version", self.current_registry_version, "RG-010"),
            ("schema_version", self.current_schema_version, "SC-010"),
            ("ontology_version", self.current_ontology_version, "ON-010"),
        ]

        for field, current, code_prefix in version_checks:
            supplied = metadata.get(field)
            if supplied is None:
                issues.append(
                    ValidationIssue(
                        validator=self.name,
                        field=f"metadata.{field}",
                        message=f"Missing {field}",
                        severity=ValidationSeverity.WARNING,
                        code=f"VN-{code_prefix[-3:]}-001"
                    )
                )
            else:
                if not self._compatible(supplied, current):
                    issues.append(
                        ValidationIssue(
                            validator=self.name,
                            field=f"metadata.{field}",
                            message=f"{field} {supplied} is incompatible with current {current}",
                            severity=ValidationSeverity.ERROR,
                            code=f"VN-{code_prefix[-3:]}-002"
                        )
                    )
                elif self._is_deprecated(supplied):
                    issues.append(
                        ValidationIssue(
                            validator=self.name,
                            field=f"metadata.{field}",
                            message=f"{field} {supplied} is deprecated",
                            severity=ValidationSeverity.WARNING,
                            code=f"VN-{code_prefix[-3:]}-003"
                        )
                    )

        return issues

    def _compatible(self, supplied: str, current: str) -> bool:
        """Check semantic version compatibility (same major, supplied <= current)."""
        try:
            supplied_v = version.parse(supplied)
            current_v = version.parse(current)
            return supplied_v.major == current_v.major and supplied_v <= current_v
        except Exception:
            return False

    def _is_deprecated(self, supplied: str) -> bool:
        """Check if version is below minimum supported."""
        try:
            return version.parse(supplied) < version.parse(self.minimum_supported_version)
        except Exception:
            return False
