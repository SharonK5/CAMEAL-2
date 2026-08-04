"""
Connector registry.
"""

from typing import Dict, Type

from .base import BaseConnector
from .exceptions import ConnectorNotFoundError


class ConnectorRegistry:

    _registry: Dict[str, Type[BaseConnector]] = {}

    @classmethod
    def register(
        cls,
        name: str,
        connector: Type[BaseConnector],
    ) -> None:

        cls._registry[name] = connector

    @classmethod
    def get(
        cls,
        name: str,
    ) -> Type[BaseConnector]:

        if name not in cls._registry:
            raise ConnectorNotFoundError(name)

        return cls._registry[name]

    @classmethod
    def exists(cls, name: str) -> bool:

        return name in cls._registry

    @classmethod
    def list(cls):

        return sorted(cls._registry.keys())
