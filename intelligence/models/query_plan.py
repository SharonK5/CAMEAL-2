from dataclasses import dataclass, field
from typing import List


@dataclass(frozen=True)
class QueryPlan:

    plan_id: str

    intent: str

    retrieval_strategy: str

    sources: List[str] = field(
        default_factory=list
    )

    operations: List[str] = field(
        default_factory=list
    )

    required_context: List[str] = field(
        default_factory=list
    )

    confidence_threshold: float = 0.85
