# ingestion/models/evidence.py
from pydantic import BaseModel
from typing import Optional, Dict, Any

class Evidence(BaseModel):
    id: str
    artifact_id: str
    source: str                # e.g., "document", "image"
    content: str
    confidence: float
    metadata: Dict[str, Any] = {}
