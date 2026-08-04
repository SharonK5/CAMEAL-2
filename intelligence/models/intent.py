from dataclasses import dataclass, field
from typing import Dict, List
from datetime import datetime, timezone
from uuid import uuid4


@dataclass(frozen=True)
class Intent:

    intent_id: str = field(
        default_factory=lambda: str(uuid4())
    )

    name: str = ""

    category: str = ""

    domain: str = ""

    confidence: float = 0.0

    entities: Dict[str, str] = field(
        default_factory=dict
    )

    constraints: Dict[str, str] = field(
        default_factory=dict
    )

    required_capabilities: List[str] = field(
        default_factory=list
    )

    created_at: datetime = field(
        default_factory=lambda:
        datetime.now(timezone.utc)
    )
