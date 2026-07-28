# repository/knowledge_repository/models.py
from dataclasses import dataclass, field
from typing import Optional, Dict, Any, List
from ..models import BaseEntity

@dataclass
class Concept(BaseEntity):
    name: str
    description: str
    synonyms: List[str] = field(default_factory=list)
    related_concepts: List[str] = field(default_factory=list)

@dataclass
class KnowledgeEntity(BaseEntity):   # renamed to avoid confusion with BaseEntity
    name: str
    type: str  # e.g., "institution", "person", "policy"
    description: str
    relations: List[Dict[str, str]] = field(default_factory=list)

@dataclass
class Policy(BaseEntity):
    title: str
    jurisdiction: str
    domain: str
    summary: str
    effective_date: str
    status: str
    related_policies: List[str] = field(default_factory=list)

@dataclass
class Framework(BaseEntity):
    name: str
    domain: str
    description: str
    components: List[str] = field(default_factory=list)
