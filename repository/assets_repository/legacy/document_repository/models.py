# repository/decision_memory/document_repository/models.py
from dataclasses import dataclass, field
from typing import Optional, Dict, Any, List

from ...foundation.models import BaseEntity


@dataclass
class DocumentVersion(BaseEntity):
    """A version of a document."""
    version: str
    content: str
    created_at: str
    created_by: Optional[str] = None
    changes: Optional[str] = None


@dataclass
class Draft(BaseEntity):
    """A draft document."""
    title: str
    content: str
    domain: str
    jurisdiction: Optional[str] = None
    author: Optional[str] = None
    status: str = "draft"  # draft, under_review, approved
    versions: List[DocumentVersion] = field(default_factory=list)


@dataclass
class ReviewedDocument(BaseEntity):
    """A document that has been reviewed."""
    draft_id: str
    title: str
    content: str
    reviewers: List[str] = field(default_factory=list)
    review_date: Optional[str] = None
    comments: List[str] = field(default_factory=list)
    status: str = "reviewed"  # reviewed, approved, rejected


@dataclass
class ApprovedDocument(BaseEntity):
    """An approved document (final version)."""
    title: str
    content: str
    domain: str
    jurisdiction: Optional[str] = None
    version: str = "1.0"
    approved_by: Optional[str] = None
    approved_at: Optional[str] = None
    draft_id: Optional[str] = None
    reviewed_document_id: Optional[str] = None
    decision_id: Optional[str] = None  # if the document supports a decision
