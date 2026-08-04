"""
Query routing engine.

Maps understood queries
to execution workflows.
"""


class QueryRouter:


    def __init__(
        self,
        routing_policy: dict,
    ):

        self.policy = routing_policy



    def route(
        self,
        intent: str
    ) -> list:


        return self.policy.get(
            intent,
            []
        )
