"""
Collection of processing artifacts.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from .artifact import Artifact


@dataclass(slots=True)
class ArtifactCollection:

    artifacts: list[Artifact] = field(
        default_factory=list
    )

    def add(self, artifact: Artifact):

        self.artifacts.append(artifact)

    def remove(self, artifact_id: str):

        self.artifacts = [
            a
            for a in self.artifacts
            if a.id != artifact_id
        ]

    def find(self, artifact_id: str):

        for artifact in self.artifacts:

            if artifact.id == artifact_id:

                return artifact

        return None

    def find_by_type(
        self,
        artifact_type: str,
    ):

        return [
            artifact
            for artifact in self.artifacts
            if artifact.artifact_type == artifact_type
        ]

    def __iter__(self):

        return iter(self.artifacts)

    def __len__(self):

        return len(self.artifacts)
