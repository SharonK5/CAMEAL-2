"""
Base messaging connector contract.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, Iterator


class MessagingConnector(ABC):
    """
    Abstract messaging connector.

    All messaging providers must implement this interface.
    """

    def __init__(
        self,
        config,
    ):
        self.config = config
        self.connected = False


    @abstractmethod
    def connect(self) -> None:
        """
        Establish connection.
        """
        ...


    @abstractmethod
    def disconnect(self) -> None:
        """
        Close connection.
        """
        ...


    @abstractmethod
    def consume(
        self,
    ) -> Iterator[Dict[str, Any]]:
        """
        Consume messages.

        Returns normalized messages.
        """
        ...


    @abstractmethod
    def publish(
        self,
        message: Dict[str, Any],
    ) -> None:
        """
        Publish message.
        """
        ...


    def health(self) -> Dict[str, Any]:
        """
        Connector health status.
        """

        return {
            "connected": self.connected,
            "provider": self.__class__.__name__,
        }
