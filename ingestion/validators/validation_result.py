"""
Standard validation response object.
"""

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class ValidationResult:
    """
    Result returned by all validators.
    """

    validator: str

    passed: bool

    errors: List[str] = field(
        default_factory=list
    )

    warnings: List[str] = field(
        default_factory=list
    )

    metadata: Dict = field(
        default_factory=dict
    )


    def add_error(self, message: str):
        self.errors.append(message)
        self.passed = False


    def add_warning(self, message: str):
        self.warnings.append(message)
