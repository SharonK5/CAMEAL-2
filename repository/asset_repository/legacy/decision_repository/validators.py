# repository/decision_memory/decision_repository/validators.py
from ...foundation.exceptions import ValidationError


class DecisionValidator:
    @staticmethod
    def validate_decision(decision: "Decision") -> None:
        if not decision.question:
            raise ValidationError("Decision question is required")
        if not decision.domain:
            raise ValidationError("Domain is required")

    @staticmethod
    def validate_recommendation(recommendation: "Recommendation") -> None:
        if not recommendation.title:
            raise ValidationError("Recommendation title is required")
        if recommendation.confidence is not None and (recommendation.confidence < 0 or recommendation.confidence > 1):
            raise ValidationError("Confidence must be between 0 and 1")

    @staticmethod
    def validate_scenario(scenario: "Scenario") -> None:
        if not scenario.title:
            raise ValidationError("Scenario title is required")
