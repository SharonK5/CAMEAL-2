"""
Manifest Serialization Utilities
"""

from dataclasses import asdict
from datetime import datetime

from .artifact_manifest import ArtifactManifest


class ManifestSerializer:

    @staticmethod
    def to_dict(
        manifest: ArtifactManifest
    ) -> dict:

        data = asdict(manifest)

        for key, value in data.items():

            if isinstance(
                value,
                datetime
            ):
                data[key] = value.isoformat()

        return data

    @staticmethod
    def from_dict(
        data: dict
    ) -> ArtifactManifest:

        for field in (
            "ingested_at",
            "last_modified"
        ):

            if field in data and data[field]:

                data[field] = (
                    datetime.fromisoformat(
                        data[field]
                    )
                )

        return ArtifactManifest(
            **data
        )

    @staticmethod
    def to_json(
        manifest: ArtifactManifest
    ) -> dict:

        return ManifestSerializer.to_dict(
            manifest
        )

    @staticmethod
    def from_json(
        data: dict
    ) -> ArtifactManifest:

        return ManifestSerializer.from_dict(
            data
        )
