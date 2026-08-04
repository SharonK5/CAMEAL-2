"""
Duplicate detection.
"""

from __future__ import annotations

from typing import Dict


class DeduplicationEngine:
    """
    Exact duplicate detector.
    """

    def __init__(self):

        self._fingerprints: Dict[str, str] = {}

    def register(
        self,
        artifact_id: str,
        fingerprint: str,
    ) -> None:

        self._fingerprints[fingerprint] = artifact_id

    def exists(
        self,
        fingerprint: str,
    ) -> bool:

        return fingerprint in self._fingerprints

    def get_duplicate(
        self,
        fingerprint: str,
    ) -> str | None:

        return self._fingerprints.get(fingerprint)

    def remove(
        self,
        fingerprint: str,
    ) -> None:

        self._fingerprints.pop(fingerprint, None)

    def clear(self):

        self._fingerprints.clear()
