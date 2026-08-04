"""
Messaging connector registry.
"""

from typing import Dict, Type

from .base import MessagingConnector


class MessagingRegistry:
    """
    Stores available messaging providers.
    """

    _providers: Dict[
        str,
        Type[MessagingConnector]
    ] = {}


    @classmethod
    def register(
        cls,
        name: str,
        connector: Type[MessagingConnector],
    ):

        cls._providers[
            name.lower()
        ] = connector



    @classmethod
    def get(
        cls,
        name: str,
    ):

        provider = cls._providers.get(
            name.lower()
        )

        if not provider:
            raise ValueError(
                f"Unknown messaging provider: {name}"
            )

        return provider



    @classmethod
    def available(cls):

        return list(
            cls._providers.keys()
        )



    @classmethod
    def remove(
        cls,
        name: str,
    ):

        cls._providers.pop(
            name.lower(),
            None
        )
