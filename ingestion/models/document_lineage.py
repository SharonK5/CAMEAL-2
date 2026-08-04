"""
Document lineage.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True, frozen=True)
class DocumentLineage:

    source_uri: str

    connector: str

    connector_version: str

    original_filename: str

    checksum: str

    fingerprint: str

    ingestion_timestamp: datetime

    parent_document: str | None = None

    derived_from: str | None = None
