# repository/intelligence_memory/analytics_repository/validators.py
from ...foundation.exceptions import ValidationError


class AnalyticsValidator:
    @staticmethod
    def validate_analysis(analysis: "Analysis") -> None:
        if not analysis.title:
            raise ValidationError("Analysis title is required")
        if not analysis.analysis_type:
            raise ValidationError("Analysis type is required")
        if not analysis.domain:
            raise ValidationError("Domain is required")
        for res in analysis.results:
            if res.confidence is not None and (res.confidence < 0 or res.confidence > 1):
                raise ValidationError(f"Confidence must be between 0 and 1, got {res.confidence}")

    @staticmethod
    def validate_prediction(pred: "PredictionResult") -> None:
        if not pred.analysis_id:
            raise ValidationError("Prediction must reference an analysis")
        if not pred.variable:
            raise ValidationError("Variable is required")
        if pred.confidence_score is not None and (pred.confidence_score < 0 or pred.confidence_score > 1):
            raise ValidationError("Confidence score must be between 0 and 1")
        if pred.confidence_lower is not None and pred.confidence_upper is not None:
            if pred.confidence_lower > pred.confidence_upper:
                raise ValidationError("Confidence lower bound must be ≤ upper bound")
        if pred.uncertainty is not None and pred.uncertainty < 0:
            raise ValidationError("Uncertainty must be non‑negative")

    @staticmethod
    def validate_scenario(scenario: "Scenario") -> None:
        if not scenario.title:
            raise ValidationError("Scenario title is required")
        if not scenario.domain:
            raise ValidationError("Domain is required")
        if scenario.confidence is not None and (scenario.confidence < 0 or scenario.confidence > 1):
            raise ValidationError("Confidence must be between 0 and 1")

    @staticmethod
    def validate_insight(insight: "Insight") -> None:
        if not insight.title:
            raise ValidationError("Insight title is required")
        if not insight.domain:
            raise ValidationError("Domain is required")
        if insight.confidence is not None and (insight.confidence < 0 or insight.confidence > 1):
            raise ValidationError("Confidence must be between 0 and 1")
