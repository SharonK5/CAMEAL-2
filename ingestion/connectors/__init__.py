"""
CAMEAL Ingestion Connector Framework.

Provides a unified interface for all ingestion connectors.

Architecture:

    IngestionEngine
            │
            ▼
     ConnectorManager
            │
            ▼
     ConnectorFactory
            │
            ▼
     ConnectorRegistry
            │
            ▼
      BaseConnector
            │
     Provider Connectors
"""

from .base import BaseConnector
from .factory import ConnectorFactory
from .registry import ConnectorRegistry
from .manager import ConnectorManager

__all__ = [
    "BaseConnector",
    "ConnectorFactory",
    "ConnectorRegistry",
    "ConnectorManager",
]
