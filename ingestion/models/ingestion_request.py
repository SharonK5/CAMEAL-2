# ingestion/models/ingestion_request.py

from __future__ import annotations

from typing import Any, Dict

from pydantic import BaseModel, Field


class IngestionRequest(BaseModel):
    """
    External ingestion request.

    Represents the input boundary only.
    Runtime execution state belongs to ExecutionContext.
    """

    source_uri: str

    source_type: str
    """
    Examples:
    - file
    - directory
    - api
    - database
    - email
    - stream
    """

    ingestion_type: str = "document"
    """
    Workflow category:
    - document
    - batch
    - evidence
    """

    options: Dict[str, Any] = Field(
        default_factory=dict
    )

    metadata: Dict[str, Any] = Field(
        default_factory=dict
    )
