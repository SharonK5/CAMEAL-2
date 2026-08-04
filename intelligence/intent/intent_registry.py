"""
Intent Registry.

Stores available intent definitions.
"""

from typing import Dict, Optional


class IntentRegistry:

    def __init__(self):

        self._intents: Dict = {}



    def register(
        self,
        name: str,
        definition: dict,
    ):

        self._intents[name] = definition



    def get(
        self,
        name: str,
    ) -> Optional[dict]:

        return self._intents.get(name)



    def exists(
        self,
        name: str,
    ) -> bool:

        return name in self._intents



    def list_intents(self):

        return list(
            self._intents.keys()
        )
