"""
CAMEAL Messaging Connector Framework.

Provides dynamic message ingestion connectors:
- Kafka
- RabbitMQ
- MQTT
- Redis Streams

Architecture:
IngestionEngine
      |
      v
MessagingFactory
      |
      v
MessagingRegistry
      |
      v
MessagingConnector
"""

from .base import MessagingConnector
from .registry import MessagingRegistry
from .factory import MessagingFactory
from .configuration import MessagingConfig


__all__ = [
    "MessagingConnector",
    "MessagingRegistry",
    "MessagingFactory",
    "MessagingConfig",
]
