"""
Messaging connector factory.
"""

from .registry import MessagingRegistry
from .configuration import MessagingConfig


class MessagingFactory:
    """
    Creates messaging connectors dynamically.
    """


    @staticmethod
    def create(
        config: MessagingConfig,
    ):

        config.validate()

        connector_class = (
            MessagingRegistry.get(
                config.provider
            )
        )

        return connector_class(
            config=config
        )
