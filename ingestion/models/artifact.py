# ingestion/models/artifact.py
from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from datetime import datetime
from .document import Document
from .enums import ArtifactType, ArtifactLifecycleState, SerializationFormat, CompressionType

class Artifact(BaseModel):
    """Final stored artifact after ingestion."""
    id: str
    document: Document
    storage_uri: str
    chunks: List[str] = []                    # chunk IDs
    evidence_ids: List[str] = []              # evidence IDs
    provenance_id: Optional[str] = None

    # New fields using enums
    artifact_type: ArtifactType = ArtifactType.SOURCE_DOCUMENT
    lifecycle_state: ArtifactLifecycleState = ArtifactLifecycleState.CREATED
    serialization_format: SerializationFormat = SerializationFormat.JSON
    compression: CompressionType = CompressionType.NONE

    metadata: Dict[str, Any] = {}
    created_at: datetime = datetime.utcnow()
    updated_at: datetime = datetime.utcnow()
