# ingestion/models/provenance.py
from pydantic import BaseModel
from typing import List, Dict, Any
from datetime import datetime

class Provenance(BaseModel):
    id: str
    artifact_id: str
    source_uri: str
    ingestion_pipeline: str
    stages_executed: List[str]
    start_time: datetime
    end_time: datetime
    metadata: Dict[str, Any] = {}
