# repository/learning_memory/query_history_repository/models.py
from dataclasses import dataclass, field
from typing import Optional, Dict, Any, List

from ...foundation.models import BaseEntity


@dataclass
class Query(BaseEntity):
    """A user query or system request."""
    user_id: str
    query_text: str
    domain: Optional[str] = None
    jurisdiction: Optional[str] = None
    context: Dict[str, Any] = field(default_factory=dict)
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class Response(BaseEntity):
    """A response to a query."""
    query_id: str
    response_text: str
    confidence: Optional[float] = None
    sources: List[str] = field(default_factory=list)  # evidence/analysis IDs
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class Feedback(BaseEntity):
    """User feedback on a response."""
    response_id: str
    rating: Optional[float] = None  # 0.0 – 1.0
    comment: Optional[str] = None
    helpful: bool = False
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class AuditTrail(BaseEntity):
    """Audit trail entry for a query or response."""
    entity_id: str
    entity_type: str  # "query", "response", "feedback"
    action: str  # "created", "updated", "viewed", "deleted"
    actor: str
    timestamp: str
    details: Dict[str, Any] = field(default_factory=dict)
