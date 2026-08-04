from dataclasses import dataclass, field
from typing import Dict

from .query import Query
from .intent import Intent
from .query_plan import QueryPlan


@dataclass(frozen=True)
class ExecutionRequest:

    request_id: str

    query: Query

    intent: Intent

    plan: QueryPlan

    execution_mode: str = "standard"

    parameters: Dict = field(
        default_factory=dict
    )
