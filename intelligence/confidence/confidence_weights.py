"""
CAMEAL Confidence Weights

Provides configurable confidence weights for the Evidence Trust model.

Weights should be loaded from governance policy rather than hard-coded.
"""

from dataclasses import dataclass
from pathlib import Path
from typing import Dict

import yaml


@dataclass(frozen=True)
class ConfidenceWeights:
    source: float
    method: float
    context: float
    temporal: float
    verification: float
    governance: float
    analytical: float

    @property
    def total(self) -> float:
        return (
            self.source
            + self.method
            + self.context
            + self.temporal
            + self.verification
            + self.governance
            + self.analytical
        )

    def validate(self) -> None:
        """
        Validate weight values.
        """

        values = {
            "source": self.source,
            "method": self.method,
            "context": self.context,
            "temporal": self.temporal,
            "verification": self.verification,
            "governance": self.governance,
            "analytical": self.analytical,
        }

        for name, value in values.items():
            if value < 0:
                raise ValueError(
                    f"Weight '{name}' cannot be negative."
                )

        if abs(self.total - 1.0) > 0.0001:
            raise ValueError(
                f"Confidence weights must sum to 1.0 (current={self.total:.3f})"
            )

    @classmethod
    def from_dict(cls, data: Dict) -> "ConfidenceWeights":
        weights = cls(
            source=data["source"],
            method=data["method"],
            context=data["context"],
            temporal=data["temporal"],
            verification=data["verification"],
            governance=data["governance"],
            analytical=data["analytical"],
        )

        weights.validate()

        return weights

    @classmethod
    def from_yaml(cls, path: str | Path) -> "ConfidenceWeights":
        with open(path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)

        return cls.from_dict(data["weights"])
