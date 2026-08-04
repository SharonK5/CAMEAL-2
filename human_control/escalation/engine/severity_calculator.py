"""
CAMEAL Escalation Severity Calculator

Determines the severity of an escalation after it has already
been identified by the Rule Evaluator.

This component does NOT decide whether an escalation occurs.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Dict, List


class SeverityLevel(str, Enum):
    INFORMATIONAL = "informational"
    WARNING = "warning"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass
class SeverityResult:
    level: SeverityLevel
    score: float
    contributors: List[str]


class SeverityCalculator:

    def __init__(self, parameters: Dict):

        self.parameters = parameters

    def calculate(self, indicators: Dict) -> SeverityResult:

        score = 0.0
        contributors = []

        risk = indicators.get("risk_score", 0.0)
        confidence = indicators.get("confidence", 1.0)
        quality = indicators.get("quality_score", 1.0)
        conflict = indicators.get("conflict_score", 0.0)
        security = indicators.get("security_score", 0.0)
        governance = indicators.get("governance_score", 0.0)

        # -------------------------------------------------
        # Risk
        # -------------------------------------------------

        score += risk * 0.35

        if risk >= 0.80:
            contributors.append("high_risk")

        # -------------------------------------------------
        # Confidence
        # -------------------------------------------------

        confidence_penalty = 1.0 - confidence

        score += confidence_penalty * 0.20

        if confidence < 0.85:
            contributors.append("low_confidence")

        # -------------------------------------------------
        # Evidence Quality
        # -------------------------------------------------

        quality_penalty = 1.0 - quality

        score += quality_penalty * 0.15

        if quality < 0.75:
            contributors.append("poor_quality")

        # -------------------------------------------------
        # Conflict
        # -------------------------------------------------

        score += conflict * 0.15

        if conflict >= 0.60:
            contributors.append("knowledge_conflict")

        # -------------------------------------------------
        # Security
        # -------------------------------------------------

        score += security * 0.10

        if security >= 0.70:
            contributors.append("security_event")

        # -------------------------------------------------
        # Governance
        # -------------------------------------------------

        score += governance * 0.05

        if governance >= 0.70:
            contributors.append("governance_violation")

        score = min(score, 1.0)

        return SeverityResult(
            level=self._classify(score),
            score=round(score, 3),
            contributors=contributors
        )

    def _classify(self, score: float) -> SeverityLevel:

        thresholds = self.parameters["severity"]

        if score >= thresholds["critical"]["minimum"]:
            return SeverityLevel.CRITICAL

        if score >= thresholds["high"]["minimum"]:
            return SeverityLevel.HIGH

        if score >= thresholds["warning"]["minimum"]:
            return SeverityLevel.WARNING

        return SeverityLevel.INFORMATIONAL
