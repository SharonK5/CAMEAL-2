"""
CAMEAL Context Completeness Validator (Profile-Aware)
"""

from typing import Dict, List, Any, Optional
from .base_validator import BaseValidator
from .validation_report import ValidationIssue, ValidationSeverity
from context.profiles.evidence_profile import EvidenceProfile, DimensionRequirement, PROFILES


class CompletenessValidator(BaseValidator):
    name = "CompletenessValidator"

    def __init__(self, profiles: Dict[str, EvidenceProfile] = None):
        self.profiles = profiles or PROFILES

    def validate(self, context: Dict[str, Any]) -> List[ValidationIssue]:
        issues = []
        evidence_type = context.get("evidence_type", "unknown")
        profile = self.profiles.get(evidence_type)
        if not profile:
            profile = EvidenceProfile(
                evidence_type="default",
                dimensions={dim: DimensionRequirement.OPTIONAL for dim in ["spatial", "temporal", "jurisdictional", "institutional", "operational", "environmental"]}
            )
        for dimension, requirement in profile.dimensions.items():
            present = dimension in context and context[dimension] is not None
            if requirement == DimensionRequirement.REQUIRED and not present:
                issues.append(ValidationIssue(
                    validator=self.name,
                    field=dimension,
                    message=f"Required dimension '{dimension}' missing for {evidence_type}",
                    severity=ValidationSeverity.ERROR,
                    code="CM-010"
                ))
            elif requirement == DimensionRequirement.REQUIRED and present:
                # Check attributes depending on dimension
                if dimension == "temporal":
                    self._check_temporal_attributes(context[dimension], issues)
                else:
                    self._check_minimal_attributes(dimension, context[dimension], issues)
            elif requirement == DimensionRequirement.OPTIONAL and not present:
                issues.append(ValidationIssue(
                    validator=self.name,
                    field=dimension,
                    message=f"Optional dimension '{dimension}' not provided for {evidence_type}",
                    severity=ValidationSeverity.INFO,
                    code="CM-020"
                ))
            elif requirement == DimensionRequirement.NOT_APPLICABLE and present:
                issues.append(ValidationIssue(
                    validator=self.name,
                    field=dimension,
                    message=f"Dimension '{dimension}' present but not applicable for {evidence_type}",
                    severity=ValidationSeverity.WARNING,
                    code="CM-030"
                ))
        return issues

    def _check_minimal_attributes(self, dimension: str, data: Dict, issues: List):
        required_attrs = {
            "spatial": ["location"],
            "jurisdictional": ["authority"],
            "institutional": ["organization"],
            "operational": ["process"],
        }
        attrs = required_attrs.get(dimension, [])
        for attr in attrs:
            if attr not in data:
                issues.append(ValidationIssue(
                    validator=self.name,
                    field=f"{dimension}.{attr}",
                    message=f"{dimension} missing required attribute '{attr}'",
                    severity=ValidationSeverity.WARNING,
                    code="CM-040"
                ))

    def _check_temporal_attributes(self, data: Dict, issues: List):
        has_timestamp = "timestamp" in data
        has_valid_from_to = "valid_from" in data and "valid_to" in data
        has_start_end = "start" in data and "end" in data
        has_season_year = "season" in data and "year" in data
        has_interval = "interval" in data  # e.g., "Q1 2025"

        if not (has_timestamp or has_valid_from_to or has_start_end or has_season_year or has_interval):
            issues.append(ValidationIssue(
                validator=self.name,
                field="temporal",
                message="Temporal must have one of: timestamp, (valid_from & valid_to), (start & end), (season & year), or interval",
                severity=ValidationSeverity.WARNING,
                code="CM-050"
            ))
