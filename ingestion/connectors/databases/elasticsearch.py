"""
Elasticsearch connector.
"""

from ..base import BaseConnector
from ..registry import ConnectorRegistry


class ElasticsearchConnector(BaseConnector):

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
    "elasticsearch",
    ElasticsearchConnector,
)
