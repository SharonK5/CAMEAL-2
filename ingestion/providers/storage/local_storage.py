# ingestion/providers/storage/local_storage.py
from ingestion.contracts import StorageProvider
from ingestion.models import Artifact
from ingestion.models.enums import StorageOperation, StorageAccessMode
import os
import json
from pathlib import Path

class LocalStorageProvider(StorageProvider):
    def __init__(self, base_path: str = "/tmp/artifacts"):
        self.base_path = Path(base_path)
        self.base_path.mkdir(parents=True, exist_ok=True)

    def store_artifact(self, artifact: Artifact, mode: StorageAccessMode = StorageAccessMode.READ_WRITE) -> str:
        artifact_path = self.base_path / f"{artifact.id}.json"
        with open(artifact_path, "w") as f:
            # Use artifact.serialization_format to determine output format
            if artifact.serialization_format == "json":
                json.dump(artifact.dict(), f, default=str)
            else:
                raise NotImplementedError(f"Serialization {artifact.serialization_format} not supported")
        return f"file://{artifact_path.absolute()}"

    def retrieve_artifact(self, artifact_id: str) -> Artifact:
        path = self.base_path / f"{artifact_id}.json"
        with open(path, "r") as f:
            data = json.load(f)
        return Artifact(**data)

    def delete_artifact(self, artifact_id: str) -> bool:
        path = self.base_path / f"{artifact_id}.json"
        if path.exists():
            path.unlink()
            return True
        return False

    def operation_allowed(self, operation: StorageOperation, artifact: Artifact) -> bool:
        # Simple implementation: all operations allowed
        return True
