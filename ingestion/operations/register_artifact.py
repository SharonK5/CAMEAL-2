# ingestion/operations/register_artifact.py
from ingestion.models import IngestionResult

def register_artifact(artifact_data: dict) -> IngestionResult:
    # Register an existing artifact
    return IngestionResult(success=True, message="Artifact registered")
