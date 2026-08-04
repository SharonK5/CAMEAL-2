"""
Document ontology enumerations.

Defines stable document concepts used across
ingestion, context, retrieval, governance,
and evidence systems.
"""

from enum import Enum


class DocumentFormat(str, Enum):
    """
    Physical / digital representation format.
    """

    PDF = "pdf"
    WORD = "word"
    EXCEL = "excel"
    CSV = "csv"
    JSON = "json"
    XML = "xml"
    HTML = "html"
    MARKDOWN = "markdown"
    IMAGE = "image"
    AUDIO = "audio"
    VIDEO = "video"


class DocumentType(str, Enum):
    """
    Semantic classification of documents.
    """

    POLICY = "policy"

    LAW = "law"

    REGULATION = "regulation"

    FRAMEWORK = "framework"

    STANDARD = "standard"

    GUIDELINE = "guideline"

    REPORT = "report"

    RESEARCH = "research"

    DATASET = "dataset"

    EVIDENCE = "evidence"

    PROCEDURE = "procedure"

    STRATEGY = "strategy"



class DocumentAccessLevel(str, Enum):
    """
    Document visibility classification.
    """

    PUBLIC = "public"

    INTERNAL = "internal"

    RESTRICTED = "restricted"

    CONFIDENTIAL = "confidential"



class DocumentStructure(str, Enum):
    """
    Structural characteristics.
    """

    UNSTRUCTURED = "unstructured"

    SEMI_STRUCTURED = "semi_structured"

    STRUCTURED = "structured"



class DocumentLanguage(str, Enum):

    ENGLISH = "english"

    MULTILINGUAL = "multilingual"

    UNKNOWN = "unknown"
