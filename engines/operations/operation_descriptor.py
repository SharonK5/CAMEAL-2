"""
Operation Descriptor Contract

Immutable operation definition used by the DynamicExecutionEngine.

Operations are versioned artifacts.
Changes require a new descriptor version.
"""

from dataclasses import dataclass, field
from typing import Optional, Type, Tuple, Mapping


@dataclass(frozen=True)
class OperationDescriptor:
    """
    Immutable operation manifest.

    Any modification requires creating
    a new descriptor version.
    """

    name: str

    workflow: str

    version: str

    description: str = ""

    input_model: Optional[Type] = None

    output_model: Optional[Type] = None

    tags: Tuple[str, ...] = ()

    enabled: bool = True

    metadata: Mapping = field(
        default_factory=dict
    )


    def __post_init__(self):

        self._validate()


    def _validate(self):

        if not self.name:
            raise ValueError(
                "Operation name cannot be empty"
            )

        if not self.workflow:
            raise ValueError(
                "Workflow reference required"
            )

        if not self.version:
            raise ValueError(
                "Operation version required"
            )


    @property
    def identity(self) -> str:
        """
        Immutable identity key.
        """

        return (
            f"{self.name}:"
            f"{self.version}"
        )


    def to_dict(self):

        return {
            "identity": self.identity,
            "name": self.name,
            "workflow": self.workflow,
            "version": self.version,
            "description": self.description,
            "tags": self.tags,
            "enabled": self.enabled,
            "metadata": dict(self.metadata)
        }
