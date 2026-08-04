"""
Artifact Manifest Manager.
"""

from __future__ import annotations

from pathlib import Path
from typing import Dict

from .artifact_manifest import ArtifactManifest
from .checksum import Checksum


class ManifestManager:
    """
    Maintains artifact manifests during ingestion.
    """

    def __init__(self):
        self._manifests: Dict[str, ArtifactManifest] = {}

    def create_manifest(
        self,
        path: str | Path,
        connector: str = "filesystem",
        metadata: dict | None = None,
    ) -> ArtifactManifest:
        """
        Create a manifest from a file.
        """

        file_path = Path(path)

        checksum = Checksum.compute_file(file_path)

        manifest = ArtifactManifest(
            source=str(file_path),
            connector=connector,
            location=str(file_path),
            checksum=checksum,
            size=file_path.stat().st_size,
            metadata=metadata or {},
        )

        self._manifests[manifest.artifact_id] = manifest

        return manifest

    def exists(self, checksum: str) -> bool:
        """
        Check whether a checksum already exists.
        """

        return any(
            m.checksum == checksum
            for m in self._manifests.values()
        )

    def get(self, artifact_id: str) -> ArtifactManifest | None:
        """
        Retrieve a manifest.
        """

        return self._manifests.get(artifact_id)

    def list(self):
        """
        Return all manifests.
        """

        return list(self._manifests.values())

    def remove(self, artifact_id: str):
        """
        Remove a manifest.
        """

        self._manifests.pop(artifact_id, None)

    def clear(self):
        """
        Clear all manifests.
        """

        self._manifests.clear()
