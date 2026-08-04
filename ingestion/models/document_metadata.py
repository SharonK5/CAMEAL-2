"""
Document metadata.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


@dataclass(slots=True)
class DocumentMetadata:

    title: str | None = None

    author: str | None = None

    created: datetime | None = None

    modified: datetime | None = None

    ingested: datetime = field(
        default_factory=lambda: datetime.now(
            timezone.utc
        )
    )

    version: str = "1.0"

    tags: list[str] = field(
        default_factory=list
    )

    attributes: dict = field(
        default_factory=dict
    )
