"""
Processing lifecycle and pipeline enumerations.

Used across ingestion, transformation,
normalization, extraction and AI pipelines.
"""

from enum import Enum


class ProcessingStage(str, Enum):
    """
    Canonical processing stages.
    """

    ACQUISITION = "acquisition"

    VALIDATION = "validation"

    EXTRACTION = "extraction"

    OCR = "ocr"

    PARSING = "parsing"

    NORMALIZATION = "normalization"

    CLEANING = "cleaning"

    ENRICHMENT = "enrichment"

    CHUNKING = "chunking"

    EMBEDDING = "embedding"

    INDEXING = "indexing"

    QUALITY_ASSESSMENT = "quality_assessment"

    STORAGE = "storage"

    PUBLICATION = "publication"



class ProcessingStatus(str, Enum):
    """
    Runtime state of processing.
    """

    CREATED = "created"

    QUEUED = "queued"

    RUNNING = "running"

    COMPLETED = "completed"

    FAILED = "failed"

    PARTIAL = "partial"

    CANCELLED = "cancelled"



class ProcessingMode(str, Enum):
    """
    Processing execution pattern.
    """

    SINGLE = "single"

    BATCH = "batch"

    STREAM = "stream"

    INCREMENTAL = "incremental"

    REPROCESS = "reprocess"
