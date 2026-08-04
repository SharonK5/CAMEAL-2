# ingestion/stages/__init__.py

from .acquisition import AcquisitionStage
from .authentication import AuthenticationStage
from .format_detection import FormatDetectionStage

from .integrity_check import IntegrityCheckStage
from .checksum import ChecksumStage
from .duplicate_detection import DuplicateDetectionStage

from .extraction import ExtractionStage
from .ocr import OCRStage
from .parsing import ParsingStage

from .cleaning import CleaningStage
from .normalization import NormalizationStage

from .metadata_extraction import MetadataExtractionStage

from .chunking import ChunkingStage
from .embedding import EmbeddingStage

from .evidence_mapping import EvidenceMappingStage

from .validation import ValidationStage
from .quality_assessment import QualityAssessmentStage

from .provenance_capture import ProvenanceCaptureStage

from .storage import StorageStage


__all__ = [
    "AcquisitionStage",
    "AuthenticationStage",
    "FormatDetectionStage",

    "IntegrityCheckStage",
    "ChecksumStage",
    "DuplicateDetectionStage",

    "ExtractionStage",
    "OCRStage",
    "ParsingStage",

    "CleaningStage",
    "NormalizationStage",

    "MetadataExtractionStage",

    "ChunkingStage",
    "EmbeddingStage",

    "EvidenceMappingStage",

    "ValidationStage",
    "QualityAssessmentStage",

    "ProvenanceCaptureStage",

    "StorageStage",
]
