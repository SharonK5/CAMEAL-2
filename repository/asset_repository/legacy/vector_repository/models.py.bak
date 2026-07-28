# repository/intelligence_memory/vector_repository/models.py
from dataclasses import dataclass, field
from typing import Optional, Dict, Any, List

from ...foundation.models import BaseEntity


@dataclass
class SemanticIndex(BaseEntity):
    """A semantic index (collection of embeddings) with metadata."""
    name: str
    domain: str
    description: Optional[str] = None
    model_name: Optional[str] = None
    dimension: int
    total_vectors: int = 0


@dataclass
class Embedding(BaseEntity):
    """A single embedding vector with associated metadata."""
    index_id: str
    vector_id: str
    content: str
    embedding: List[float] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)  # inherits from BaseEntity, but we keep for domain fields
    # We'll keep metadata for domain-specific fields; it's fine to have both.
    # But to avoid shadowing, use a different name, e.g., `extra_metadata`.
    # However, BaseEntity already has `metadata`. We'll use `attributes` for domain-specific.
    # For compatibility, we'll rename to `attributes`.
    attributes: Dict[str, Any] = field(default_factory=dict)
    score: Optional[float] = None  # for search results


@dataclass
class RetrievalMetadata(BaseEntity):
    """Metadata about a retrieval operation."""
    query: str
    index_id: str
    top_k: int
    results: List[Dict[str, Any]] = field(default_factory=list)
    latency_ms: Optional[float] = None
