# ingestion/models/lineage.py
from pydantic import BaseModel
from typing import List

class Lineage(BaseModel):
    artifact_id: str
    parent_ids: List[str]     # upstream artifacts
    child_ids: List[str]      # downstream artifacts
