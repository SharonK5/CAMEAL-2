"""
Artifact Inventory

Maintains an in-memory catalog of ingested artifacts.
Persistence is delegated to persistence.py.
"""

from typing import Dict, List, Optional

from .artifact_manifest import ArtifactManifest


class ArtifactInventory:
    """
    Tracks all known artifact manifests.
    """

    def __init__(self):
        self._artifacts: Dict[str, ArtifactManifest] = {}

    def add(self, manifest: ArtifactManifest) -> None:
        """
        Register or update an artifact.
        """
        self._artifacts[manifest.artifact_id] = manifest

    def remove(self, artifact_id: str) -> None:
        """
        Remove an artifact.
        """
        self._artifacts.pop(artifact_id, None)

    def get(self, artifact_id: str) -> Optional[ArtifactManifest]:
        """
        Retrieve a manifest.
        """
        return self._artifacts.get(artifact_id)

    def exists(self, artifact_id: str) -> bool:
        return artifact_id in self._artifacts

    def all(self) -> List[ArtifactManifest]:
        """
        Return all registered manifests.
        """
        return list(self._artifacts.values())

    def clear(self) -> None:
        self._artifacts.clear()

    def count(self) -> int:
        return len(self._artifacts)
