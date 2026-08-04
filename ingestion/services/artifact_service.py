# ingestion/services/artifact_service.py
from ingestion.models import Artifact

class ArtifactService:
    def get_artifact(self, artifact_id: str) -> Artifact:
        # fetch from storage provider
        pass

    def save_artifact(self, artifact: Artifact) -> str:
        # store
        return artifact.id
