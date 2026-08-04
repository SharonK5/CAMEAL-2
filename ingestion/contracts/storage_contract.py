# ingestion/contracts/storage_contract.py
from abc import ABC, abstractmethod
from typing import Optional
from ingestion.models.artifact import Artifact
from ingestion.models.enums import StorageOperation, StorageAccessMode

class StorageProvider(ABC):
    @abstractmethod
    def store_artifact(self, artifact: Artifact, mode: StorageAccessMode = StorageAccessMode.READ_WRITE) -> str:
        """Store the artifact and return its URI."""
        pass

    @abstractmethod
    def retrieve_artifact(self, artifact_id: str) -> Optional[Artifact]:
        pass

    @abstractmethod
    def delete_artifact(self, artifact_id: str) -> bool:
        pass

    @abstractmethod
    def operation_allowed(self, operation: StorageOperation, artifact: Artifact) -> bool:
        """Check if the operation is permitted on the given artifact."""
        pass
