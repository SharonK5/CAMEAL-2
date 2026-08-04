# repository/data_memory/evidence_repository/models.py
from dataclasses import dataclass, field
from typing import Optional, Dict, Any, List

from ...foundation.models import BaseEntity


@dataclass
class EvidenceClaim:
    """A single claim with supporting evidence."""
    claim: str
    confidence: float
    source_id: str
    source_type: str
    supporting_ids: List[str] = field(default_factory=list)
    conflicting_ids: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class EvidenceObject(BaseEntity):
    """An evidence object containing one or more claims."""
    title: str
    claims: List[EvidenceClaim] = field(default_factory=list)
    source: str
    jurisdiction: Optional[str] = None
    domain: Optional[str] = None
    validated: bool = False
    validator: Optional[str] = None
    validation_date: Optional[str] = None
