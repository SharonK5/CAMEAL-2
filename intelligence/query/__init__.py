"""
CAMEAL Query Intelligence Layer.

Responsible for:
- parsing requests
- normalizing queries
- generating embeddings
- creating execution plans

Does not execute workflows.
"""

from .query_plan import QueryPlan
from .query_analyzer import QueryAnalyzer
from .query_router import QueryRouter
from .query_embedding import QueryEmbedder


__all__ = [
    "QueryPlan",
    "QueryAnalyzer",
    "QueryRouter",
    "QueryEmbedder",
]
