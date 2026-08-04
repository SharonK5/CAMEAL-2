"""
CAMEAL Context Scoring Engine

Evaluates:
- completeness
- confidence
- freshness
- consistency
- provenance
- overall context quality
"""

from datetime import datetime, timezone


class ContextScorer:

    CORE_DIMENSIONS = [
        "spatial",
        "temporal",
        "jurisdictional",
        "institutional",
        "operational"
    ]

    def __init__(self, weights=None):

        self.weights = weights or {

            "completeness": 0.25,
            "confidence": 0.25,
            "freshness": 0.15,
            "consistency": 0.20,
            "provenance": 0.15
        }


    def score(self, context):

        scores = {

            "completeness":
                self.calculate_completeness(context),

            "confidence":
                self.calculate_confidence(context),

            "freshness":
                self.calculate_freshness(context),

            "consistency":
                self.calculate_consistency(context),

            "provenance":
                self.calculate_provenance(context)
        }


        scores["overall"] = self.calculate_overall(scores)


        return {

            "context_quality": scores,

            "timestamp":
                datetime.now(timezone.utc).isoformat()
        }



    def calculate_completeness(self, context):

        present = 0

        for dimension in self.CORE_DIMENSIONS:

            if context.get(dimension):

                present += 1


        return round(
            present / len(self.CORE_DIMENSIONS),
            3
        )



    def calculate_confidence(self, context):

        confidence_values = []


        for dimension, value in context.items():

            if isinstance(value, dict):

                confidence = value.get(
                    "confidence"
                )

                if confidence:
                    confidence_values.append(
                        confidence
                    )


        if not confidence_values:

            return 0.5


        return round(
            sum(confidence_values)
            /
            len(confidence_values),
            3
        )



    def calculate_freshness(self, context):

        updated = context.get(
            "updated_at"
        )


        if not updated:

            return 0.5


        updated_time = datetime.fromisoformat(
            updated
        )

        age_days = (
            datetime.now(timezone.utc)
            -
            updated_time
        ).days


        if age_days <= 30:
            return 1.0

        if age_days <= 180:
            return 0.75

        if age_days <= 365:
            return 0.5


        return 0.25



    def calculate_consistency(self, context):

        conflicts = context.get(
            "conflicts",
            []
        )

        if conflicts:

            return max(
                0,
                1 - (len(conflicts) * 0.2)
            )


        return 1.0



    def calculate_provenance(self, context):

        provenance = context.get(
            "provenance"
        )


        if provenance:

            return 1.0


        return 0.3



    def calculate_overall(self, scores):

        total = 0


        for metric, weight in self.weights.items():

            total += (
                scores[metric]
                *
                weight
            )


        return round(total, 3)
