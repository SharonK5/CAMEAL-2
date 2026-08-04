"""
CAMEAL Ingestion Manifest Package.

Provides artifact manifest management, checksums, version tracking,
and ingestion metadata.
"""

from .artifact_manifest import ArtifactManifest
from .manifest_manager import ManifestManager
from .checksum import Checksum

__all__ = [
    "ArtifactManifest",
    "ManifestManager",
    "Checksum",
]
