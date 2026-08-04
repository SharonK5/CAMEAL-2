# ingestion/validators/base_validator.py
"""
Base validator interface.
"""

from abc import ABC, abstractmethod


class Validator(ABC):
    """Abstract base class for all validators."""

    @abstractmethod
    def validate(self, context) -> bool:
        """Perform validation on the given context. Return True if valid."""
        pass

    @abstractmethod
    def get_name(self) -> str:
        """Return the validator's unique name."""
        pass
