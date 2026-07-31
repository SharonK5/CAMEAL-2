"""
CAMEAL Context Conflict Validator

Detects contradictory context across dimensions using ontology-aware containment.

Responsibilities:
- Spatial vs. Jurisdictional containment
- Institutional operating area vs. spatial location
- Operational period vs. temporal context
- Environmental location vs. spatial context (bidirectional)
- Temporal range validity
- Operational status vs. temporal expiry
- Confidence inconsistencies across dimensions

Does NOT:
- Resolve conflicts
- Infer missing context
- Enrich context
"""

from typing import Dict, Any, List, Optional
from datetime import datetime

from .base_validator import BaseValidator
from .validation_report import ValidationIssue, ValidationSeverity


class ConflictValidator(BaseValidator):
    """
    Validates cross‑dimensional consistency and detects contradictions.
    Uses ontology-aware containment checks.
    """

    name = "ConflictValidator"

    def __init__(
        self,
        ontology_service: Any,
        strict_mode: bool = True,
        check_confidence_conflicts: bool = True
    ):
        self.ontology = ontology_service
        self.strict_mode = strict_mode
        self.check_confidence_conflicts = check_confidence_conflicts

    def validate(
        self,
        context: Dict[str, Any]
    ) -> List[ValidationIssue]:
        issues = []

        # 1. Spatial vs. Jurisdictional
        self._validate_spatial_jurisdiction(context, issues)

        # 2. Institutional vs. Spatial
        self._validate_institutional_alignment(context, issues)

        # 3. Operational vs. Temporal
        self._validate_operational_alignment(context, issues)

        # 4. Environmental vs. Spatial (bidirectional)
        self._validate_environmental_alignment(context, issues)

        # 5. Temporal range
        self._validate_temporal_range(context, issues)

        # 6. Operational status vs. Temporal expiry
        self._validate_operational_temporal_expiry(context, issues)

        # 7. Confidence conflicts
        if self.check_confidence_conflicts:
            self._validate_confidence_consistency(context, issues)

        # 8. Operational vs. Jurisdictional
        self._validate_operational_jurisdiction(context, issues)

        return issues

    # ------------------------------------------------------------------
    # Conflict checks (ontology-aware)
    # ------------------------------------------------------------------

    def _validate_spatial_jurisdiction(
        self,
        context: Dict[str, Any],
        issues: List[ValidationIssue]
    ):
        spatial = context.get("spatial")
        jurisdiction = context.get("jurisdictional")
        if not spatial or not jurisdiction:
            return

        spatial_unit = spatial.get("location")
        jurisdiction_unit = jurisdiction.get("area")

        if spatial_unit and jurisdiction_unit:
            if not self.ontology.contains(jurisdiction_unit, spatial_unit):
                severity = ValidationSeverity.ERROR if self.strict_mode else ValidationSeverity.WARNING
                issues.append(
                    ValidationIssue(
                        validator=self.name,
                        field="jurisdictional.area",
                        message=(
                            f"Location '{spatial_unit}' is not contained within "
                            f"jurisdiction '{jurisdiction_unit}'."
                        ),
                        severity=severity,
                        code="CF-010"
                    )
                )

    def _validate_institutional_alignment(
        self,
        context: Dict[str, Any],
        issues: List[ValidationIssue]
    ):
        institution = context.get("institutional", {})
        spatial = context.get("spatial", {})
        operating_areas = institution.get("operating_area")
        location = spatial.get("location")

        if operating_areas and location:
            contained = False
            for area in operating_areas:
                if self.ontology.contains(area, location):
                    contained = True
                    break
            if not contained:
                severity = ValidationSeverity.ERROR if self.strict_mode else ValidationSeverity.WARNING
                issues.append(
                    ValidationIssue(
                        validator=self.name,
                        field="institutional.operating_area",
                        message=(
                            f"Institution operating areas do not contain "
                            f"location '{location}'."
                        ),
                        severity=severity,
                        code="CF-020"
                    )
                )

    def _validate_operational_alignment(
        self,
        context: Dict[str, Any],
        issues: List[ValidationIssue]
    ):
        operational = context.get("operational", {})
        temporal = context.get("temporal", {})
        active_period = operational.get("active_period")
        context_period = temporal.get("period")

        if active_period and context_period and context_period not in active_period:
            severity = ValidationSeverity.ERROR if self.strict_mode else ValidationSeverity.WARNING
            issues.append(
                ValidationIssue(
                    validator=self.name,
                    field="operational.active_period",
                    message=(
                        f"Operational period '{active_period}' does not contain "
                        f"temporal context period '{context_period}'."
                    ),
                    severity=severity,
                    code="CF-030"
                )
            )

    def _validate_environmental_alignment(
        self,
        context: Dict[str, Any],
        issues: List[ValidationIssue]
    ):
        environmental = context.get("environmental")
        spatial = context.get("spatial")
        if not environmental or not spatial:
            return

        env_location = environmental.get("location")
        spatial_location = spatial.get("location")

        if env_location and spatial_location:
            # Check containment in either direction
            env_in_spatial = self.ontology.contains(spatial_location, env_location)
            spatial_in_env = self.ontology.contains(env_location, spatial_location)

            if not (env_in_spatial or spatial_in_env):
                severity = ValidationSeverity.ERROR if self.strict_mode else ValidationSeverity.WARNING
                issues.append(
                    ValidationIssue(
                        validator=self.name,
                        field="environmental.location",
                        message=(
                            f"Environmental location '{env_location}' and spatial location "
                            f"'{spatial_location}' are not in a hierarchical relationship."
                        ),
                        severity=severity,
                        code="CF-040"
                    )
                )

    # ------------------------------------------------------------------
    # Other conflict checks (unchanged)
    # ------------------------------------------------------------------

    def _validate_temporal_range(
        self,
        context: Dict[str, Any],
        issues: List[ValidationIssue]
    ):
        temporal = context.get("temporal", {})
        start = temporal.get("start_date")
        end = temporal.get("end_date")

        if start and end:
            try:
                start_dt = self._parse_date(start)
                end_dt = self._parse_date(end)
                if start_dt and end_dt and start_dt > end_dt:
                    issues.append(
                        ValidationIssue(
                            validator=self.name,
                            field="temporal.start_date",
                            message="Temporal start date occurs after end date.",
                            severity=ValidationSeverity.ERROR,
                            code="CF-050"
                        )
                    )
            except (ValueError, TypeError):
                pass

    def _validate_operational_temporal_expiry(
        self,
        context: Dict[str, Any],
        issues: List[ValidationIssue]
    ):
        operational = context.get("operational", {})
        temporal = context.get("temporal", {})
        status = operational.get("status")
        valid_to = temporal.get("valid_to")

        if status and valid_to:
            try:
                expiry = self._parse_date(valid_to)
                if expiry and expiry < datetime.now().astimezone():
                    if status == "active":
                        issues.append(
                            ValidationIssue(
                                validator=self.name,
                                field="operational.status",
                                message=(
                                    "Operational status is 'active' but "
                                    "temporal context has expired."
                                ),
                                severity=ValidationSeverity.ERROR,
                                code="CF-060"
                            )
                        )
                    elif status in ("planned", "suspended"):
                        issues.append(
                            ValidationIssue(
                                validator=self.name,
                                field="operational.status",
                                message=(
                                    f"Operational status '{status}' but "
                                    "temporal context has expired."
                                ),
                                severity=ValidationSeverity.WARNING,
                                code="CF-061"
                            )
                        )
            except (ValueError, TypeError):
                pass

    def _validate_confidence_consistency(
        self,
        context: Dict[str, Any],
        issues: List[ValidationIssue]
    ):
        confidences = {}
        for dim in ["spatial", "temporal", "jurisdictional", "institutional", "operational", "environmental"]:
            dim_data = context.get(dim)
            if dim_data and isinstance(dim_data, dict):
                conf = dim_data.get("confidence")
                if conf is not None and isinstance(conf, (int, float)):
                    confidences[dim] = conf

        if len(confidences) >= 2:
            max_conf = max(confidences.values())
            min_conf = min(confidences.values())
            if max_conf - min_conf > 0.3:
                issues.append(
                    ValidationIssue(
                        validator=self.name,
                        field="confidence",
                        message=(
                            f"Large confidence discrepancy across dimensions: "
                            f"max={max_conf:.2f}, min={min_conf:.2f}"
                        ),
                        severity=ValidationSeverity.WARNING,
                        code="CF-070"
                    )
                )

    def _validate_operational_jurisdiction(
        self,
        context: Dict[str, Any],
        issues: List[ValidationIssue]
    ):
        operational = context.get("operational", {})
        jurisdiction = context.get("jurisdictional", {})
        op_actor = operational.get("actor")
        jur_authority = jurisdiction.get("authority")

        if op_actor and "government" in str(op_actor).lower() and not jur_authority:
            issues.append(
                ValidationIssue(
                    validator=self.name,
                    field="jurisdictional.authority",
                    message=(
                        "Operational actor is a government entity but "
                        "jurisdictional authority is missing."
                    ),
                    severity=ValidationSeverity.WARNING,
                    code="CF-080"
                )
            )

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _parse_date(self, value: Any) -> Optional[datetime]:
        if isinstance(value, datetime):
            return value
        if isinstance(value, str):
            try:
                return datetime.fromisoformat(value.replace("Z", "+00:00"))
            except ValueError:
                return None
        return None
