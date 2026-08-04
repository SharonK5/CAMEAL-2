"""
Artifact Manifest Model
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Dict, Optional
from uuid import uuid4


@dataclass(slots=True)
class ArtifactManifest:
    """
    Represents a single ingested artifact.
    """

    artifact_id: str = field(default_factory=lambda: str(uuid4()))

    source: str = ""
    connector: str = ""
    location: str = ""

    checksum: str = ""

    mime_type: str = ""

    size: int = 0

    version: int = 1

    status: str = "NEW"

    created_at: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    updated_at: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    metadata: Dict[str, Any] = field(default_factory=dict)

    parent_artifact: Optional[str] = None
