# ingestion/providers/file_storage.py

from pathlib import Path
from typing import Optional
import json
from datetime import datetime, timezone

from ingestion.contracts.storage_contract import StorageProvider
from ingestion.models.artifact import Artifact
from ingestion.models.enums import StorageOperation, StorageAccessMode


class FileStorageProvider(StorageProvider):
    """
    File-based storage provider.
    """

    def __init__(self, base_path: Optional[Path] = None):
        self.base_path = base_path or Path("/tmp/ingestion_storage")
        self.base_path.mkdir(parents=True, exist_ok=True)

    def store_artifact(
        self,
        artifact: Artifact,
        mode: StorageAccessMode = StorageAccessMode.READ_WRITE
    ) -> str:
        """
        Store an artifact to disk.
        """
        # Store the artifact metadata as JSON
        metadata_path = self.base_path / f"{artifact.id}.metadata.json"
        
        # Create a serializable dict
        artifact_dict = {
            "id": artifact.id,
            "storage_uri": artifact.storage_uri,
            "chunks": artifact.chunks or [],
            "evidence_ids": artifact.evidence_ids or [],
            "provenance_id": artifact.provenance_id,
            "artifact_type": artifact.artifact_type.value if artifact.artifact_type else None,
            "lifecycle_state": artifact.lifecycle_state.value if artifact.lifecycle_state else None,
            "created_at": artifact.created_at.isoformat() if artifact.created_at else None,
            "updated_at": artifact.updated_at.isoformat() if artifact.updated_at else None,
        }
        
        # Remove None values
        artifact_dict = {k: v for k, v in artifact_dict.items() if v is not None}
        
        metadata_path.write_text(
            json.dumps(artifact_dict, indent=2),
            encoding="utf-8"
        )
        
        # Store content separately if available
        if artifact.document and artifact.document.content:
            content_path = self.base_path / f"{artifact.id}.txt"
            content_path.write_text(artifact.document.content, encoding="utf-8")
            artifact.storage_uri = str(content_path)
        
        return str(metadata_path)

    def retrieve_artifact(self, artifact_id: str) -> Optional[Artifact]:
        """
        Retrieve an artifact from disk.
        """
        metadata_path = self.base_path / f"{artifact_id}.metadata.json"
        if metadata_path.exists():
            data = json.loads(metadata_path.read_text(encoding="utf-8"))
            # Reconstruct artifact
            return Artifact(
                id=data["id"],
                storage_uri=data.get("storage_uri", ""),
                chunks=data.get("chunks", []),
                evidence_ids=data.get("evidence_ids", []),
                provenance_id=data.get("provenance_id"),
            )
        return None

    def delete_artifact(self, artifact_id: str) -> bool:
        """
        Delete an artifact from disk.
        """
        metadata_path = self.base_path / f"{artifact_id}.metadata.json"
        content_path = self.base_path / f"{artifact_id}.txt"
        
        deleted = False
        if metadata_path.exists():
            metadata_path.unlink()
            deleted = True
        if content_path.exists():
            content_path.unlink()
            deleted = True
        return deleted

    def operation_allowed(
        self,
        operation: StorageOperation,
        artifact: Artifact
    ) -> bool:
        """
        Check if the operation is permitted.
        """
        # Allow all operations for file storage
        return True
