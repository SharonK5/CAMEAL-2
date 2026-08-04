from typing import Dict, Any


class IntentRegistry:
    """
    Registry for supported system intents.

    Intent definitions should come from:
    - YAML policies
    - plugins
    - domain modules

    This registry only stores and retrieves them.
    """

    def __init__(self):
        self._intents: Dict[str, Any] = {}

    def register(
        self,
        name: str,
        definition: Any
    ):
        if name in self._intents:
            raise ValueError(
                f"Intent already registered: {name}"
            )

        self._intents[name] = definition


    def get(
        self,
        name: str
    ):
        return self._intents.get(name)


    def exists(
        self,
        name: str
    ) -> bool:
        return name in self._intents


    def list(self):
        return list(self._intents.keys())


    def remove(
        self,
        name: str
    ):
        self._intents.pop(name, None)
