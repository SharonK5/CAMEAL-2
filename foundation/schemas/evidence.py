"""
CAMEAL Evidence Schema

Canonical evidence object shared across the platform.

Used by:
- Ingestion Service
- Extraction Service
- Context Engine
- Knowledge Repository
- Reasoning Engine
- Governance
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Dict, List, Optional
from uuid import uuid4


class EvidenceType(Enum):
    DOCUMENT = "document"
    DATASET = "dataset"
    OBSERVATION = "observation"
    IMAGE = "image"
    AUDIO = "audio"
    VIDEO = "video"
    SENSOR = "sensor"
    REPORT = "report"
    POLICY = "policy"
    MODEL_OUTPUT = "model_output"


class EvidenceStatus(Enum):
    INGESTED = "ingested"
    VALIDATED = "validated"
    REJECTED = "rejected"
    ARCHIVED = "archived"


@dataclass
class Evidence:

    id: str = field(
        default_factory=lambda: f"EVD-{uuid4().hex[:12]}"
    )

    title: str = ""

    evidence_type: EvidenceType = (
        EvidenceType.DOCUMENT
    )

    source_id: str = ""

    source_name: str = ""

    source_uri: Optional[str] = None

    content: Any = None

    content_hash: Optional[str] = None

    mime_type: Optional[str] = None

    language: Optional[str] = None

    tags: List[str] = field(default_factory=list)

    metadata: Dict[str, Any] = field(default_factory=dict)

    provenance_id: Optional[str] = None

    context_id: Optional[str] = None

    version: str = "1.0"

    status: EvidenceStatus = (
        EvidenceStatus.INGESTED
    )

    created_at: datetime = field(
        default_factory=lambda:
        datetime.now(timezone.utc)
    )

    updated_at: Optional[datetime] = None

    def validate(self) -> None:
        """
        Validate required evidence fields.
        Raises ValueError if invalid.
        """

        if not self.title:
            raise ValueError("title is required")

        if not self.source_id:
            raise ValueError("source_id is required")

        if self.content is None:
            raise ValueError("content is required")

    def update_status(
        self,
        status: EvidenceStatus
    ) -> None:
        self.status = status
        self.updated_at = datetime.now(
            timezone.utc
        )

    def add_tag(
        self,
        tag: str
    ) -> None:
        if tag not in self.tags:
            self.tags.append(tag)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "title": self.title,
            "evidence_type": self.evidence_type.value,
            "source_id": self.source_id,
            "source_name": self.source_name,
            "source_uri": self.source_uri,
            "content": self.content,
            "content_hash": self.content_hash,
            "mime_type": self.mime_type,
            "language": self.language,
            "tags": self.tags,
            "metadata": self.metadata,
            "provenance_id": self.provenance_id,
            "context_id": self.context_id,
            "version": self.version,
            "status": self.status.value,
            "created_at": self.created_at.isoformat(),
            "updated_at": (
                self.updated_at.isoformat()
                if self.updated_at
                else None
            ),
        }
