"""
CAMEAL Dynamic Priority Engine

Adjusts priority based on historical
performance and learning signals.
"""

from collections import defaultdict



class DynamicPriority:


    def __init__(self):

        self.history = defaultdict(
            list
        )



    def record_outcome(
        self,
        domain,
        outcome
    ):

        self.history[domain].append(
            outcome
        )



    def adjustment_factor(
        self,
        domain
    ):


        outcomes = self.history.get(
            domain,
            []
        )


        if not outcomes:

            return 1.0



        failure_rate = (

            sum(
                1
                for x in outcomes
                if x == "poor"
            )
            /
            len(outcomes)

        )


        if failure_rate > 0.5:

            return 1.25


        if failure_rate > 0.25:

            return 1.10


        return 1.0



    def adjust(
        self,
        score,
        domain
    ):


        factor = self.adjustment_factor(
            domain
        )


        return min(

            int(
                score *
                factor
            ),

            100

        )
