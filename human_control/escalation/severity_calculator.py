"""
CAMEAL Escalation Severity Calculator
"""


class SeverityCalculator:


    def calculate(
        self,
        risk_score: float = 0,
        confidence: float = 1,
        conflict_score: float = 0
    ):

        if risk_score >= 0.80:
            return "critical"

        if confidence < 0.50:
            return "critical"

        if conflict_score >= 0.70:
            return "high"

        if risk_score >= 0.60:
            return "high"

        if confidence < 0.85:
            return "warning"

        return "informational"
