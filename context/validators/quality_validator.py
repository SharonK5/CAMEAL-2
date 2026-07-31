"""
CAMEAL Context Quality Validator
"""

from typing import Dict, Any, List
from .base_validator import BaseValidator
from .validation_report import ValidationReport, ValidationIssue, ValidationSeverity


class QualityValidator(BaseValidator):
    name = "QualityValidator"

    VALIDATOR_WEIGHTS = {
        "SchemaValidator": 0.15,
        "RegistryValidator": 0.15,
        "SpatialValidator": 0.05,
        "TemporalValidator": 0.05,
        "JurisdictionalValidator": 0.05,
        "InstitutionalValidator": 0.05,
        "OperationalValidator": 0.05,
        "EnvironmentalValidator": 0.05,
        "CompletenessValidator": 0.10,
        "ConsistencyValidator": 0.10,
        "DependencyValidator": 0.05,
        "ProvenanceValidator": 0.05,
        "ConfidenceValidator": 0.05,
        "ConflictValidator": 0.10,
        "VersionValidator": 0.05,
    }

    def __init__(self, weights=None, minimum_score=0.75):
        self.weights = weights or self.VALIDATOR_WEIGHTS
        self.minimum_score = minimum_score

    def validate(self, context: Dict[str, Any]) -> List[ValidationIssue]:
        # No direct issues; the score is computed later
        return []

    @staticmethod
    def compute_score(report: ValidationReport, weights: Dict[str, float]) -> float:
        scores = {}
        for validator_name in report.validators_run:
            errors = [i for i in report.issues if i.validator == validator_name and i.severity in (ValidationSeverity.ERROR, ValidationSeverity.CRITICAL)]
            warnings = [i for i in report.issues if i.validator == validator_name and i.severity == ValidationSeverity.WARNING]
            base = 1.0
            base -= len(errors) * 0.30
            base -= len(warnings) * 0.10
            scores[validator_name] = max(0.0, base)

        total_weight = 0.0
        weighted_sum = 0.0
        for validator, weight in weights.items():
            if validator in scores:
                weighted_sum += scores[validator] * weight
                total_weight += weight

        if total_weight == 0:
            return 0.0
        score = round(weighted_sum / total_weight, 3)
        
        # Cap at 0.5 if there are any ERROR or CRITICAL issues
        if any(issue.severity in (ValidationSeverity.ERROR, ValidationSeverity.CRITICAL) for issue in report.issues):
            score = min(score, 0.5)
        return score
