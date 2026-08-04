# ingestion/api/request_models.py
from pydantic import BaseModel
from typing import Optional, Dict, Any

class IngestRequest(BaseModel):
    source_uri: str
    source_type: str = "file"   # "file", "directory", "stream"
    ingestion_type: str = "document"
    options: Dict[str, Any] = {}
