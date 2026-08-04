from typing import Dict, Any


class ExtractorRegistry:
    """
    Registry for intelligence extractors.

    Examples:
    - entity extractor
    - spatial extractor
    - temporal extractor
    - domain extractor
    """

    def __init__(self):
        self._extractors: Dict[str, Any] = {}


    def register(
        self,
        name: str,
        extractor: Any
    ):
        self._extractors[name] = extractor


    def get(
        self,
        name: str
    ):
        return self._extractors.get(name)


    def list(self):
        return list(self._extractors.keys())


    def remove(
        self,
        name: str
    ):
        self._extractors.pop(name, None)
