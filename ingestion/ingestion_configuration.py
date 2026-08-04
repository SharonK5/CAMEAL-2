"""
Ingestion Configuration

Configuration object used by the ingestion engine.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import List


@dataclass
class IngestionConfiguration:
    """Configuration for ingestion execution."""

    enable_ocr: bool = True

    enable_deduplication: bool = True

    enable_language_detection: bool = True

    enable_quality_assessment: bool = True

    enable_indexing: bool = True

    enable_provenance: bool = True

    enable_events: bool = True

    enable_security_scan: bool = True

    working_directory: Path = Path("./working")

    output_directory: Path = Path("./output")

    temporary_directory: Path = Path("./tmp")

    max_file_size_mb: int = 500

    allowed_extensions: List[str] = field(
        default_factory=lambda: [
            ".pdf",
            ".docx",
            ".xlsx",
            ".pptx",
            ".csv",
            ".json",
            ".xml",
            ".yaml",
            ".yml",
            ".txt",
            ".md",
            ".html",
            ".png",
            ".jpg",
            ".jpeg",
            ".tif",
            ".tiff",
        ]
    )
