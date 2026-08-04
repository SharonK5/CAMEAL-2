"""
Document representation.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class Representation:

    id: str

    representation_type: str

    version: str = "1.0"

    content: object = None

    metadata: dict[str, object] = field(
        default_factory=dict
    )
