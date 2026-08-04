"""
Universal lifecycle states.

Shared by documents, evidence,
models, contexts, and governance objects.
"""

from enum import Enum



class LifecycleState(str, Enum):

    CREATED = "created"

    INGESTED = "ingested"

    PROCESING = "processing"

    VALIDATING = "validating"

    ACTIVE = "active"

    APPROVED = "approved"

    REJECTED = "rejected"

    SUSPENDED = "suspended"

    SUPERSEDED = "superseded"

    ARCHIVED = "archived"

    DELETED = "deleted"



class ProcessingStage(str, Enum):

    ACQUISITION = "acquisition"

    EXTRACTION = "extraction"

    CLEANING = "cleaning"

    NORMALIZATION = "normalization"

    ENRICHMENT = "enrichment"

    VALIDATION = "validation"

    INDEXING = "indexing"

    STORAGE = "storage"



class ReviewState(str, Enum):

    NOT_REQUIRED = "not_required"

    PENDING = "pending"

    IN_REVIEW = "in_review"

    COMPLETED = "completed"

    ESCALATED = "escalated"
