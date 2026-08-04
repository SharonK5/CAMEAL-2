"""
Neo4j connector.
"""

from ..base import BaseConnector
from ..registry import ConnectorRegistry


class Neo4jConnector(BaseConnector):

    def connect(self):
        return self

    def disconnect(self):
        pass

    def discover(self):
        return []

    def read(self, source):
        return []

    def health(self):
        return True


ConnectorRegistry.register(
    "neo4j",
    Neo4jConnector,
)
