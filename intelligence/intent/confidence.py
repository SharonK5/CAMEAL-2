"""
Intent confidence calculation.
"""


class IntentConfidence:


    def score(
        self,
        classification,
        resolution=None,
    ):

        scores = []


        if classification:

            scores.append(
                classification.get(
                    "confidence",
                    0
                )
            )


        if resolution:

            scores.append(
                resolution.get(
                    "confidence",
                    0
                )
            )


        if not scores:

            return 0.0


        return sum(scores) / len(scores)
