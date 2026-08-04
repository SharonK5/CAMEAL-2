"""
Artifact lineage tracking.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import List


@dataclass(slots=True)
class LineageRecord:

    artifact_id: str

    parent_id: str | None = None

    stage: str = ""

    timestamp: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    metadata: dict = field(default_factory=dict)


class LineageTracker:
    """
    Maintains parent-child relationships.
    """

    def __init__(self):

        self._records: List[LineageRecord] = []

    def add(
        self,
        record: LineageRecord,
    ) -> None:

        self._records.append(record)

    def children(
        self,
        parent_id: str,
    ) -> List[LineageRecord]:

        return [

            record

            for record in self._records

            if record.parent_id == parent_id
        ]

    def artifact(
        self,
        artifact_id: str,
    ) -> LineageRecord | None:

        for record in self._records:

            if record.artifact_id == artifact_id:

                return record

        return None

    def all(self):

        return list(self._records)

    def clear(self):

        self._records.clear()
