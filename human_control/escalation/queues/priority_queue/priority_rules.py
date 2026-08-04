"""
CAMEAL Priority Rules

Static governance-based priority calculation.

Responsible for:
- severity weighting
- domain weighting
- risk weighting
- confidence penalties

Does NOT:
- learn from history
- change rules automatically
"""

from dataclasses import dataclass


@dataclass
class PriorityFactors:

    severity_score: int

    risk_score: int

    confidence_score: int

    impact_score: int



class PriorityRules:


    SEVERITY_WEIGHTS = {

        "critical": 40,

        "high": 30,

        "warning": 20,

        "informational": 10

    }


    DOMAIN_MULTIPLIERS = {

        "health": 1.5,

        "governance": 1.5,

        "finance": 1.4,

        "climate": 1.3,

        "agriculture": 1.2

    }


    def evaluate(self, event):


        severity = self.SEVERITY_WEIGHTS.get(

            event.get(
                "severity",
                "warning"
            ),

            20

        )


        risk = int(

            event.get(
                "risk_score",
                0
            )
            * 30

        )


        confidence = int(

            (
                1 -
                event.get(
                    "confidence",
                    1
                )
            )
            * 20

        )


        impact = min(

            int(
                event.get(
                    "affected_population",
                    0
                )
                /
                1000
            ),

            30

        )


        base_score = (

            severity
            +
            risk
            +
            confidence
            +
            impact

        )


        multiplier = self.DOMAIN_MULTIPLIERS.get(

            event.get(
                "domain"
            ),

            1.0

        )


        return min(

            int(
                base_score *
                multiplier
            ),

            100

        )
