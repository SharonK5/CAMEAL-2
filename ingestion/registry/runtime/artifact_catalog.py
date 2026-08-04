# ingestion/registry/runtime/artifact_catalog.py
from __future__ import annotations

from typing import List, Optional, Dict
from datetime import datetime

from core.registry import BaseRegistry, RegistryInfo, RegistryCategory
from ingestion.models.artifact import Artifact
from ingestion.models.enums import ArtifactLifecycleState


class ArtifactCatalog(BaseRegistry[Artifact]):
    """Catalog of artifacts produced by the ingestion pipeline."""

    def __init__(self, info: RegistryInfo | None = None) -> None:
        if info is None:
            info = RegistryInfo(
                name="artifact",
                category=RegistryCategory.RUNTIME,
                version="1.0",
                owner="ingestion",
                description="Artifact catalog with lineage and lifecycle.",
            )
        super().__init__(info)
        self._lineage: Dict[str, List[str]] = {}
        self._reverse_lineage: Dict[str, List[str]] = {}

    def create(self, artifact: Artifact, parent_ids: Optional[List[str]] = None) -> None:
        self.register(artifact.id, artifact, version="1.0")
        if parent_ids:
            for pid in parent_ids:
                self._lineage.setdefault(pid, []).append(artifact.id)
                self._reverse_lineage.setdefault(artifact.id, []).append(pid)

    def get_artifact(self, artifact_id: str, version: Optional[str] = None) -> Artifact:
        return self.resolve(artifact_id, version)

    def get_children(self, artifact_id: str) -> List[Artifact]:
        return [self.resolve(cid) for cid in self._lineage.get(artifact_id, []) if self.exists(cid)]

    def get_parents(self, artifact_id: str) -> List[Artifact]:
        return [self.resolve(pid) for pid in self._reverse_lineage.get(artifact_id, []) if self.exists(pid)]

    def get_lineage(self, artifact_id: str) -> Dict[str, List[Artifact]]:
        return {
            "parents": self.get_parents(artifact_id),
            "children": self.get_children(artifact_id),
        }

    def update_state(self, artifact_id: str, new_state: ArtifactLifecycleState) -> None:
        artifact = self.resolve(artifact_id)
        artifact.lifecycle_state = new_state
        artifact.updated_at = datetime.utcnow()
        with self._lock:
            key = f"{artifact_id}@1.0"
            if key in self._items:
                self._items[key].item = artifact
