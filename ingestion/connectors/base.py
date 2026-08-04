"""
Abstract connector interface.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, Iterable


class BaseConnector(ABC):
    """
    Base class for every ingestion connector.
    """

    name: str = "base"

    version: str = "1.0"

    def __init__(self, configuration: Dict[str, Any]):

        self.configuration = configuration

    @abstractmethod
    def connect(self) -> None:
        """Open connection."""

    @abstractmethod
    def disconnect(self) -> None:
        """Close connection."""

    @abstractmethod
    def discover(self) -> Iterable[str]:
        """
        Discover available resources.
        """

    @abstractmethod
    def read(self, resource: str):
        """
        Read a resource.
        """

    @abstractmethod
    def metadata(self, resource: str) -> Dict[str, Any]:
        """
        Return metadata.
        """

    @abstractmethod
    def health(self) -> Dict[str, Any]:
        """
        Return connector health.
        """
