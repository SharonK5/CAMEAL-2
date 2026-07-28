# repository/data_memory/knowledge_repository/models.py
from dataclasses import dataclass, field
from typing import Optional, Dict, Any, List

from ...foundation.models import BaseEntity


@dataclass
class Concept(BaseEntity):
    """A domain concept with synonyms and relationships."""
    name: str
    description: str
    synonyms: List[str] = field(default_factory=list)
    related_concepts: List[str] = field(default_factory=list)


@dataclass
class KnowledgeEntity(BaseEntity):
    """An entity (institution, person, policy, etc.) with relations."""
    name: str
    type: str  # e.g., "institution", "person", "policy"
    description: str
    relations: List[Dict[str, str]] = field(default_factory=list)  # e.g., {"type": "part_of", "target": "..."}


@dataclass
class Policy(BaseEntity):
    """A policy document with jurisdiction and status."""
    title: str
    jurisdiction: str
    domain: str
    summary: str
    effective_date: str
    status: str
    related_policies: List[str] = field(default_factory=list)


@dataclass
class Framework(BaseEntity):
    """A conceptual framework with components."""
    name: str
    domain: str
    description: str
    components: List[str] = field(default_factory=list)
