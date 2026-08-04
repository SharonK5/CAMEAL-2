"""
Document profiling model.
"""

from __future__ import annotations

from dataclasses import dataclass

from .document_statistics import DocumentStatistics


@dataclass(slots=True)
class DocumentProfile:

    resource_type: str = "unknown"

    format: str = "unknown"

    language: str = "unknown"

    is_scanned: bool = False

    is_structured: bool = False

    has_sections: bool = False

    contains_tables: bool = False

    contains_images: bool = False

    contains_figures: bool = False

    contains_references: bool = False

    contains_appendices: bool = False

    ocr_required: bool = False

    processing_priority: int = 0

    chunking_strategy: str = "semantic"

    confidence: float = 1.0

    statistics: DocumentStatistics = (
        DocumentStatistics()
    )
