"""
Messaging connector configuration models.
"""

from dataclasses import dataclass, field
from typing import Dict, Optional


@dataclass
class MessagingConfig:
    """
    Common messaging configuration.
    """

    provider: str

    endpoint: Optional[str] = None

    topic: Optional[str] = None

    queue: Optional[str] = None

    username: Optional[str] = None

    password: Optional[str] = None

    security: Dict = field(
        default_factory=dict
    )

    options: Dict = field(
        default_factory=dict
    )


    def validate(self):

        if not self.provider:
            raise ValueError(
                "Messaging provider required"
            )

        return True
