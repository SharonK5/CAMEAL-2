"""
Connector factory.
"""

from typing import Dict, Any

from .registry import ConnectorRegistry
from .base import BaseConnector


class ConnectorFactory:

    @staticmethod
    def create(
        connector_type: str,
        configuration: Dict[str, Any],
    ) -> BaseConnector:

        connector_cls = ConnectorRegistry.get(
            connector_type
        )

        return connector_cls(configuration)
