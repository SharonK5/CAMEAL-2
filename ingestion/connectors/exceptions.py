"""
Connector exceptions.
"""


class ConnectorError(Exception):
    """Base connector exception."""


class ConnectorNotFoundError(ConnectorError):
    """Unknown connector."""


class ConnectionFailedError(ConnectorError):
    """Connection failed."""


class AuthenticationError(ConnectorError):
    """Authentication failure."""


class ConnectorValidationError(ConnectorError):
    """Configuration validation error."""
