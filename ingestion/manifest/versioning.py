"""
Artifact version management.
"""

from __future__ import annotations

from enum import Enum


class VersionStatus(str, Enum):

    NEW = "new"

    UPDATED = "updated"

    UNCHANGED = "unchanged"

    ARCHIVED = "archived"


class VersionManager:
    """
    Determines artifact version state.
    """

    @staticmethod
    def determine_status(
        previous_fingerprint: str | None,
        current_fingerprint: str,
    ) -> VersionStatus:

        if previous_fingerprint is None:
            return VersionStatus.NEW

        if previous_fingerprint == current_fingerprint:
            return VersionStatus.UNCHANGED

        return VersionStatus.UPDATED

    @staticmethod
    def next_version(
        current_version: int | None,
    ) -> int:

        if current_version is None:
            return 1

        return current_version + 1
