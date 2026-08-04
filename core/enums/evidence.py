"""
Evidence ontology enumerations.

Used by evidence extraction, validation,
confidence scoring, and governance decisions.
"""

from enum import Enum



class EvidenceType(str, Enum):
    """
    Nature of evidence.
    """

    DOCUMENTARY = "documentary"

    EMPIRICAL = "empirical"

    OBSERVATIONAL = "observational"

    STATISTICAL = "statistical"

    EXPERT = "expert"

    POLICY = "policy"

    LEGAL = "legal"

    SENSOR = "sensor"

    COMPUTATIONAL = "computational"

    HUMAN_REPORTED = "human_reported"



class EvidenceClass(str, Enum):
    """
    Evidence maturity classification.
    """

    RAW = "raw"

    PROCESSED = "processed"

    VALIDATED = "validated"

    VERIFIED = "verified"

    DERIVED = "derived"



class EvidenceQuality(str, Enum):
    """
    High-level quality state.

    Detailed scoring belongs in policy configuration.
    """

    UNKNOWN = "unknown"

    LOW = "low"

    MEDIUM = "medium"

    HIGH = "high"

    VERIFIED = "verified"



class EvidenceStatus(str, Enum):

    CREATED = "created"

    REVIEW_PENDING = "review_pending"

    APPROVED = "approved"

    REJECTED = "rejected"

    SUPERSEDED = "superseded"



class EvidenceOrigin(str, Enum):

    HUMAN = "human"

    MACHINE = "machine"

    SENSOR = "sensor"

    MODEL = "model"

    EXTERNAL_SOURCE = "external_source"
