"""
PostgreSQL connector.
"""

from ..base import BaseConnector
from ..registry import ConnectorRegistry


class PostgreSQLConnector(BaseConnector):

    def connect(self):
        # psycopg implementation goes here
        return self

    def disconnect(self):
        pass

    def discover(self):
        # Return tables or schemas
        return []

    def read(self, source):
        # Read rows
        return []

    def health(self):
        return True


ConnectorRegistry.register(
    "postgres",
    PostgreSQLConnector,
)
