"""
Domain detection.
"""

from dataclasses import dataclass


@dataclass
class Domain:

    name: str
    confidence: float



class DomainDetector:
    """
    Detects knowledge domains.
    """

    def __init__(
        self,
        registry=None,
    ):

        self.registry = registry



    def detect(
        self,
        text: str,
    ):

        if not self.registry:
            return []

        return self.registry.match(
            text
        )
