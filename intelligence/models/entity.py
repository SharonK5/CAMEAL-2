from dataclasses import dataclass, field
from typing import Dict


@dataclass(frozen=True)
class Entity:

    name: str

    entity_type: str

    value: str

    confidence: float = 0.0

    attributes: Dict[str, str] = field(
        default_factory=dict
    )
