"""
Query execution contract.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Any


@dataclass(frozen=True)
class QueryPlan:

    query_id: str

    original_query: str

    normalized_query: str

    intent: str

    domain: str | None = None

    entities: Dict[str, Any] = field(
        default_factory=dict
    )

    retrieval_strategy: str | None = None

    execution_workflow: List[str] = field(
        default_factory=list
    )

    embedding: Any = None

    confidence: float = 0.0
