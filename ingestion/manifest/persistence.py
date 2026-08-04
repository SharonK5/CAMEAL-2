"""
Manifest Persistence Layer

Responsible for storing and loading manifests.

Business logic belongs to ManifestManager.
"""

import json
from pathlib import Path
from typing import List

from .artifact_manifest import ArtifactManifest
from .serializers import ManifestSerializer


class ManifestPersistence:

    def __init__(self, storage_path: str):

        self.storage_path = Path(storage_path)

        self.storage_path.mkdir(
            parents=True,
            exist_ok=True
        )

    def save(self, manifest: ArtifactManifest) -> None:

        file = (
            self.storage_path /
            f"{manifest.artifact_id}.json"
        )

        with file.open(
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(

                ManifestSerializer.to_dict(
                    manifest
                ),

                f,

                indent=4
            )

    def load(
        self,
        artifact_id: str
    ) -> ArtifactManifest:

        file = (
            self.storage_path /
            f"{artifact_id}.json"
        )

        with file.open(
            "r",
            encoding="utf-8"
        ) as f:

            return ManifestSerializer.from_dict(
                json.load(f)
            )

    def load_all(self) -> List[ArtifactManifest]:

        manifests = []

        for file in self.storage_path.glob("*.json"):

            with file.open(
                "r",
                encoding="utf-8"
            ) as f:

                manifests.append(

                    ManifestSerializer.from_dict(
                        json.load(f)
                    )
                )

        return manifests

    def delete(self, artifact_id: str):

        file = (
            self.storage_path /
            f"{artifact_id}.json"
        )

        if file.exists():
            file.unlink()
