# ingestion/models/ingestion_result.py
from pydantic import BaseModel
from typing import Optional, List
from .artifact import Artifact

class IngestionResult(BaseModel):
    success: bool
    artifact_ids: List[str] = []
    errors: List[str] = []
    message: Optional[str] = None
