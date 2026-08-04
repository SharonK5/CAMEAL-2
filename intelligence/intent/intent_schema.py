"""
Intent data contracts.
"""

from dataclasses import dataclass, field
from typing import Dict, List
from datetime import datetime, timezone
from uuid import uuid4


@dataclass(frozen=True)
class IntentResult:
    """
    Represents detected user/system intent.
    """

    intent_id: str

    intent_type: str

    domain: str

    confidence: float

    entities: Dict = field(
        default_factory=dict
    )

    constraints: Dict = field(
        default_factory=dict
    )

    workflow: List[str] = field(
        default_factory=list
    )

    created_at: datetime = field(
        default_factory=lambda:
        datetime.now(timezone.utc)
    )


    @classmethod
    def create(
        cls,
        intent_type: str,
        domain: str,
        confidence: float,
        entities=None,
        constraints=None,
        workflow=None,
    ):

        return cls(
            intent_id=str(uuid4()),

            intent_type=intent_type,

            domain=domain,

            confidence=confidence,

            entities=entities or {},

            constraints=constraints or {},

            workflow=workflow or [],
        )
