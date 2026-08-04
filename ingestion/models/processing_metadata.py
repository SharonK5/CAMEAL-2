"""
Processing metadata.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class ProcessingMetadata:

    parser: str | None = None

    normalizer: str | None = None

    chunker: str | None = None

    embedding_model: str | None = None

    ocr_engine: str | None = None

    pipeline_version: str = "1.0"

    policy_version: str = "1.0"

    processing_time: float = 0.0

    processing_node: str | None = None
