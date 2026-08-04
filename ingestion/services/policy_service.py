from typing import Any


class PolicyService:
    """
    Runtime access layer for policies.

    Registry loads.
    Service interprets.
    """


    def __init__(self, registry):
        self.registry = registry


    def get(
        self,
        name: str
    ) -> dict[str, Any]:

        return self.registry.get_policy(name)


    def enabled(
        self,
        policy: str,
        feature: str
    ) -> bool:

        data = self.get(policy)

        return data.get(
            feature,
            False
        )
