from abc import ABC, abstractmethod
from typing import Any, Dict, List

from .validation_report import ValidationIssue


class BaseValidator(ABC):
    """
    Base class for all CAMEAL context validators.
    """

    # Class attribute that can be overridden by subclasses
    name = "BaseValidator"

    def __init__(self, name: str = None):
        # Use provided name, or fall back to class attribute, or class name
        if name is not None:
            self.name = name
        elif hasattr(self, 'name') and self.name != "BaseValidator":
            # The class attribute is set (e.g., in subclasses)
            pass
        else:
            # Default to the class name
            self.name = self.__class__.__name__

    @abstractmethod
    def validate(self, context: Dict[str, Any]) -> List[ValidationIssue]:
        """
        Validate a context object.

        Returns:
            List of ValidationIssue objects.
        """
        pass
