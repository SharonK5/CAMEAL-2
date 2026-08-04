from typing import Dict, Any


class StrategyRegistry:
    """
    Registry for execution strategies.

    Strategies decide HOW intelligence operations
    should be performed.
    """

    def __init__(self):
        self._strategies: Dict[str, Any] = {}


    def register(
        self,
        name: str,
        strategy: Any
    ):
        self._strategies[name] = strategy


    def resolve(
        self,
        name: str
    ):
        strategy = self._strategies.get(name)

        if strategy is None:
            raise KeyError(
                f"Strategy not found: {name}"
            )

        return strategy


    def list(self):
        return list(self._strategies.keys())
