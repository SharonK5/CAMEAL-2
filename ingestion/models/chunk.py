# ingestion/models/chunk.py
from pydantic import BaseModel
from typing import Optional

class Chunk(BaseModel):
    id: str
    document_id: str
    content: str
    start_index: int
    end_index: int
    embedding: Optional[list[float]] = None   # vector embedding
    metadata: dict = {}
