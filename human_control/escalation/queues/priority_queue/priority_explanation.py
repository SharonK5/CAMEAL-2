"""
CAMEAL Priority Explanation

Creates human-readable justification
for priority decisions.
"""


class PriorityExplanation:


    def explain(
        self,
        event,
        score
    ):


        reasons = []


        if event.get(
            "severity"
        ) == "critical":

            reasons.append(
                "Critical severity classification"
            )


        if event.get(
            "risk_score",
            0
        ) > 0.7:

            reasons.append(
                "High risk score"
            )


        if event.get(
            "confidence",
            1
        ) < 0.8:

            reasons.append(
                "Low confidence requires review"
            )


        if event.get(
            "affected_population",
            0
        ) > 10000:

            reasons.append(
                "Large affected population"
            )


        return {

            "priority_score": score,

            "explanation": reasons,

            "explainable": True

        }
