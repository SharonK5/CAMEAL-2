# repository/intelligence_memory/graph_repository/models.py
from dataclasses import dataclass, field
from typing import Optional, Dict, Any, List

from ...foundation.models import BaseEntity


@dataclass
class GraphNode(BaseEntity):
    """A node in a knowledge graph."""
    label: str
    type: str  # e.g., concept, entity, policy, location
    properties: Dict[str, Any] = field(default_factory=dict)
    description: Optional[str] = None


@dataclass
class GraphEdge(BaseEntity):
    """An edge in a knowledge graph."""
    source_id: str
    target_id: str
    relationship: str
    properties: Dict[str, Any] = field(default_factory=dict)
    weight: Optional[float] = None


@dataclass
class Ontology(BaseEntity):
    """An ontology defining concepts and relationships."""
    name: str
    description: str
    domain: str
    version: str = "1.0"
    classes: List[Dict[str, Any]] = field(default_factory=list)
    relationships: List[Dict[str, Any]] = field(default_factory=list)


@dataclass
class CausalModel(BaseEntity):
    """A causal model (e.g., DAG) with variables and dependencies."""
    name: str
    description: str
    domain: str
    variables: List[str] = field(default_factory=list)
    edges: List[Dict[str, Any]] = field(default_factory=list)  # source -> target
    metadata: Dict[str, Any] = field(default_factory=dict)
