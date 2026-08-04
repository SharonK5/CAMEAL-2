"""
Connector lifecycle manager.
"""

from typing import Dict, Any

from .factory import ConnectorFactory
from .base import BaseConnector


class ConnectorManager:

    def __init__(self):

        self._connectors: Dict[str, BaseConnector] = {}

    def load(
        self,
        name: str,
        connector_type: str,
        configuration: Dict[str, Any],
    ) -> BaseConnector:

        connector = ConnectorFactory.create(
            connector_type,
            configuration,
        )

        self._connectors[name] = connector

        return connector

    def get(
        self,
        name: str,
    ) -> BaseConnector:

        return self._connectors[name]

    def connect_all(self):

        for connector in self._connectors.values():

            connector.connect()

    def disconnect_all(self):

        for connector in self._connectors.values():

            connector.disconnect()

    def health(self):

        return {
            name: connector.health()
            for name, connector
            in self._connectors.items()
        }
