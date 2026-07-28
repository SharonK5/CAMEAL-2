# repository/data_memory/research_repository/models.py
from dataclasses import dataclass, field
from typing import Optional, List, Dict, Any

from ...foundation.models import BaseEntity


@dataclass
class ResearchQuestion(BaseEntity):
    """A research question."""
    question: str
    domain: str
    status: str  # e.g., "active", "completed"
    context: Optional[str] = None


@dataclass
class LiteratureReview(BaseEntity):
    """A literature review entry."""
    title: str
    abstract: str
    authors: List[str]
    year: int
    journal: Optional[str] = None
    doi: Optional[str] = None
    keywords: List[str] = field(default_factory=list)
    summary: Optional[str] = None
    full_text: Optional[str] = None


@dataclass
class Publication(BaseEntity):
    """A publication entry."""
    title: str
    authors: List[str]
    year: int
    venue: str
    doi: Optional[str] = None
    abstract: Optional[str] = None
    citations: int = 0


@dataclass
class Citation(BaseEntity):
    """A citation relationship."""
    citing_id: str
    cited_id: str
    context: Optional[str] = None
