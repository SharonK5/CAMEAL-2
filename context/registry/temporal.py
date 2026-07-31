"""
===============================================================================
Module: context.temporal

Temporal governance context.
===============================================================================
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime
from typing import Any, Mapping, Optional


@dataclass(slots=True, frozen=True)
class TemporalContext:
    """
    Immutable temporal governance context.
    """

    identifier: str | None = None
    name: str | None = None

    # Primary time fields (canonical)
    timestamp: datetime = field(default_factory=lambda: datetime.now(UTC))
    start_time: datetime | str | None = None   # can be a string for YAML compatibility
    end_time: datetime | str | None = None

    # Aliases (for convenience when constructing from dict)
    # These are not stored separately; they just set start_time/end_time in __post_init__
    start: str | None = field(default=None, repr=False, compare=False)
    end: str | None = field(default=None, repr=False, compare=False)

    # Governance time
    reporting_period: str | None = None
    fiscal_year: str | None = None
    financial_quarter: str | None = None
    season: str | None = None
    phase: str | None = None

    # Versioning
    version: str | None = None
    revision: int = 1

    # Metadata
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        """Convert aliases to canonical fields if provided."""
        # If start_time is None and start is provided, set start_time
        if self.start_time is None and self.start is not None:
            object.__setattr__(self, "start_time", self.start)
        if self.end_time is None and self.end is not None:
            object.__setattr__(self, "end_time", self.end)

    def get(self, key: str, default: Any = None) -> Any:
        return self.metadata.get(key, default)

    def contains(self, key: str) -> bool:
        return key in self.metadata

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "TemporalContext":
        """
        Create an instance from a dict (e.g., loaded from YAML).
        Maps 'start' -> 'start_time' and 'end' -> 'end_time' if they exist.
        """
        data_copy = data.copy()

        # Map YAML keys to canonical field names if not already present
        if "start" in data_copy and "start_time" not in data_copy:
            data_copy["start_time"] = data_copy.pop("start")
        if "end" in data_copy and "end_time" not in data_copy:
            data_copy["end_time"] = data_copy.pop("end")

        # If metadata is a dict, keep as Mapping
        if "metadata" in data_copy and isinstance(data_copy["metadata"], dict):
            pass  # already a Mapping

        return cls(**data_copy)
