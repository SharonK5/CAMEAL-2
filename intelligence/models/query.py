from dataclasses import dataclass, field
from typing import List

from .entity import Entity


@dataclass(frozen=True)
class Query:

    query_id: str

    text: str

    normalized_text: str = ""

    language: str = "en"

    entities: List[Entity] = field(
        default_factory=list
    )

    filters: dict = field(
        default_factory=dict
    )

    metadata: dict = field(
        default_factory=dict
    )
