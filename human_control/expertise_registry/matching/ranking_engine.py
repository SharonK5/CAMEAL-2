"""
CAMEAL Expert Ranking Engine

Ranks eligible experts using
transparent scoring.
"""


class RankingEngine:


    def __init__(
        self,
        weights
    ):

        self.weights = weights


    def rank(
        self,
        experts,
        case
    ):

        ranked = []


        for expert in experts:

            score = (
                self._competency_score(
                    expert,
                    case
                )
                * self.weights["competency"]

                +

                self._authority_score(
                    expert,
                    case
                )
                * self.weights["authority"]

                +

                self._experience_score(
                    expert
                )
                * self.weights["experience"]

                +

                self._availability_score(
                    expert
                )
                * self.weights["availability"]
            )


            ranked.append(
                {
                    "expert": expert,
                    "score": round(score,2)
                }
            )


        return sorted(
            ranked,
            key=lambda x:x["score"],
            reverse=True
        )


    def _competency_score(
        self,
        expert,
        case
    ):

        return 1.0


    def _authority_score(
        self,
        expert,
        case
    ):

        return 1.0


    def _experience_score(
        self,
        expert
    ):

        return expert.get(
            "experience_score",
            0
        )


    def _availability_score(
        self,
        expert
    ):

        return expert.get(
            "availability_score",
            0
        )
