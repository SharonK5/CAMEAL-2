"""
CAMEAL Context Provenance Validator

Ensures every context element has traceable origin.

Responsibilities:
- Validate root-level provenance exists
- Validate provenance fields (source, timestamp, version)
- Verify each dimension includes provenance (if required)
- Ensure provenance completeness for auditability
- Produce structured validation findings

Does NOT:
- Modify provenance
- Enrich missing provenance
- Resolve provenance conflicts
"""

from typing import Dict, Any, List, Optional
from datetime import datetime, timezone

from .base_validator import BaseValidator
from .validation_report import ValidationIssue, ValidationSeverity


class ProvenanceValidator(BaseValidator):
    """
    Validates provenance metadata in CAMEAL context.

    Expected root context:

    {
        "provenance": {
            "source": "yaml",
            "timestamp": "2026-07-29T10:00:00Z",
            "version": "1.0.0",
            "provider": "context_registry"
        },
        "spatial": {...},
        "temporal": {...},
        ...
    }
    """

    name = "ProvenanceValidator"

    # Dimensions that must have their own provenance (as per dimension validators)
    DIMENSIONS_WITH_REQUIRED_PROVENANCE = [
        "spatial",
        "institutional",
        "operational"
    ]

    REQUIRED_ROOT_FIELDS = [
        "source",
        "timestamp"
    ]

    OPTIONAL_ROOT_FIELDS = [
        "version",
        "provider",
        "validator"
    ]

    def __init__(
        self,
        require_per_dimension_provenance: bool = True,
        enforce_required_dimensions: bool = True
    ):
        """
        Args:
            require_per_dimension_provenance: If True, each dimension that
                typically requires provenance (e.g., spatial, institutional)
                must have its own 'provenance' sub-key.
            enforce_required_dimensions: If True, dimensions listed in
                DIMENSIONS_WITH_REQUIRED_PROVENANCE are mandatory; if False,
                missing per‑dimension provenance is only a warning.
        """
        self.require_per_dimension_provenance = require_per_dimension_provenance
        self.enforce_required_dimensions = enforce_required_dimensions

    def validate(
        self,
        context: Dict[str, Any]
    ) -> List[ValidationIssue]:
        """
        Validate provenance in the full context.

        Returns:
            List of ValidationIssue objects.
        """
        issues = []

        provenance = context.get("provenance")

        # 1. Root provenance existence
        if not provenance:
            issues.append(
                ValidationIssue(
                    validator=self.name,
                    field="provenance",
                    message="Root provenance is missing.",
                    severity=ValidationSeverity.ERROR,
                    code="PV-001"
                )
            )
            # If root is missing, skip further checks to avoid cascading errors
            return issues

        # 2. Validate required root fields
        for field in self.REQUIRED_ROOT_FIELDS:
            if field not in provenance:
                issues.append(
                    ValidationIssue(
                        validator=self.name,
                        field=f"provenance.{field}",
                        message=f"Missing required provenance field: {field}",
                        severity=ValidationSeverity.ERROR,
                        code="PV-010"
                    )
                )

        # 3. Validate timestamp format (if present)
        if "timestamp" in provenance:
            try:
                datetime.fromisoformat(provenance["timestamp"].replace("Z", "+00:00"))
            except (ValueError, AttributeError):
                issues.append(
                    ValidationIssue(
                        validator=self.name,
                        field="provenance.timestamp",
                        message="Invalid ISO 8601 timestamp format",
                        severity=ValidationSeverity.ERROR,
                        code="PV-020"
                    )
                )

        # 4. Validate source is not empty
        source = provenance.get("source")
        if source is not None and not str(source).strip():
            issues.append(
                ValidationIssue(
                    validator=self.name,
                    field="provenance.source",
                    message="Provenance source cannot be empty",
                    severity=ValidationSeverity.ERROR,
                    code="PV-030"
                )
            )

        # 5. Per‑dimension provenance checks
        if self.require_per_dimension_provenance:
            self._validate_dimension_provenance(context, issues)

        return issues

    # ------------------------------------------------------------------
    # Internal validators
    # ------------------------------------------------------------------

    def _validate_dimension_provenance(
        self,
        context: Dict[str, Any],
        issues: List[ValidationIssue]
    ):
        """
        Check that each dimension that requires provenance includes it.
        """
        for dimension in self.DIMENSIONS_WITH_REQUIRED_PROVENANCE:
            dim_data = context.get(dimension)
            if dim_data is None:
                # Dimension missing; skip (other validators will flag that)
                continue

            dim_prov = dim_data.get("provenance")
            if not dim_prov:
                severity = (
                    ValidationSeverity.ERROR
                    if self.enforce_required_dimensions
                    else ValidationSeverity.WARNING
                )
                issues.append(
                    ValidationIssue(
                        validator=self.name,
                        field=f"{dimension}.provenance",
                        message=f"Missing provenance for {dimension} dimension",
                        severity=severity,
                        code="PV-040"
                    )
                )
            elif not dim_prov.get("source"):
                # Source missing inside dimension provenance
                severity = (
                    ValidationSeverity.ERROR
                    if self.enforce_required_dimensions
                    else ValidationSeverity.WARNING
                )
                issues.append(
                    ValidationIssue(
                        validator=self.name,
                        field=f"{dimension}.provenance.source",
                        message=f"Missing 'source' in {dimension} provenance",
                        severity=severity,
                        code="PV-041"
                    )
                )
