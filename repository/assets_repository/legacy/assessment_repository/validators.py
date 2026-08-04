# repository/intelligence_memory/assessment_repository/validators.py
from ...foundation.exceptions import ValidationError


class AssessmentValidator:
    """Validator for assessment objects."""

    @staticmethod
    def validate_assessment(assessment: "Assessment") -> None:
        """Validate an assessment before storage."""
        if not assessment.title:
            raise ValidationError("Assessment title is required")
        if not assessment.assessment_type:
            raise ValidationError("Assessment type is required")
        if not assessment.domain:
            raise ValidationError("Domain is required")

        # Validate confidence scores in results
        for result in assessment.results:
            if result.confidence is not None:
                if result.confidence < 0 or result.confidence > 1:
                    raise ValidationError(
                        f"Confidence for result '{result.indicator}' must be between 0 and 1"
                    )

    @staticmethod
    def validate_result(result: "AssessmentResult") -> None:
        """Validate a single result."""
        if not result.indicator:
            raise ValidationError("Result must have an indicator")
        if result.value is None:
            raise ValidationError("Result must have a value")
        if result.confidence is not None and (result.confidence < 0 or result.confidence > 1):
            raise ValidationError("Confidence must be between 0 and 1")
