# ingestion/models/document.py
from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
from datetime import datetime, timezone


class DocumentProfile(BaseModel):
    """Metadata profile of a document."""
    file_name: str
    file_size: int
    mime_type: str
    encoding: Optional[str] = None
    hash: Optional[str] = None
    created_at: Optional[datetime] = None
    modified_at: Optional[datetime] = None


class Document(BaseModel):
    """Core document model."""
    id: Optional[str] = None
    source_uri: str  # REQUIRED - source location
    profile: DocumentProfile
    content: Optional[str] = None          # extracted text
    raw_bytes: Optional[bytes] = None      # original binary
    metadata: Dict[str, Any] = Field(default_factory=dict)
    ingested_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
