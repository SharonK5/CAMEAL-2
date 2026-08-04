"""
CAMEAL Intelligence Data Models

Immutable contracts exchanged between:
- Intent Detection
- Query Analysis
- Planning
- Dynamic Execution Engine
"""

from .intent import Intent
from .query import Query
from .entity import Entity
from .query_plan import QueryPlan
from .execution_request import ExecutionRequest

__all__ = [
    "Intent",
    "Query",
    "Entity",
    "QueryPlan",
    "ExecutionRequest",
]
