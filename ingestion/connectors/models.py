from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any
from uuid import uuid4


@dataclass
class RawArtifact:

    artifact_id: str = field(
        default_factory=lambda: str(uuid4())
    )

    source_type: str = ""

    location: str = ""

    content: Any = None

    metadata: dict = field(
        default_factory=dict
    )

    retrieved_at: datetime = field(
        default_factory=lambda:
        datetime.now(timezone.utc)
    )
