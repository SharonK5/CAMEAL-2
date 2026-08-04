"""
CAMEAL Context Versioning Engine

Responsible for:
- Context snapshots
- Version comparison
- Context migrations
- Compatibility checks
- Change history tracking
- Provenance preservation

Context versioning is different from software versioning.
It tracks evolution of meaning and context states.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Any, List, Optional
import copy
import json
import yaml


@dataclass
class ContextChange:
    """
    Represents a change between context versions.
    """

    change_id: str
    from_version: str
    to_version: str
    changes: Dict[str, Any]
    reason: str
    source: str
    timestamp: str = field(
        default_factory=lambda:
        datetime.now(timezone.utc).isoformat()
    )


class ContextVersionManager:
    """
    Manages lifecycle and evolution of CAMEAL context objects.
    """

    def __init__(
        self,
        history_path: str = "context/versioning/history/context_changes.yaml"
    ):

        self.history_path = Path(history_path)

        self.history_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )


    # ---------------------------------------------------------
    # Snapshot
    # ---------------------------------------------------------

    def create_snapshot(
        self,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Creates immutable context snapshot.
        """

        snapshot = copy.deepcopy(context)

        snapshot["_snapshot"] = {
            "created_at":
                datetime.now(timezone.utc).isoformat(),

            "version":
                context.get(
                    "context_version",
                    "1.0.0"
                )
        }

        return snapshot


    # ---------------------------------------------------------
    # Compare Versions
    # ---------------------------------------------------------

    def compare_versions(
        self,
        old_context: Dict[str, Any],
        new_context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Compare two context states.
        """

        changes = {
            "added": {},
            "removed": {},
            "modified": {}
        }

        old_keys = set(old_context.keys())
        new_keys = set(new_context.keys())


        # Added fields
        for key in new_keys - old_keys:

            changes["added"][key] = new_context[key]


        # Removed fields
        for key in old_keys - new_keys:

            changes["removed"][key] = old_context[key]


        # Modified fields
        for key in old_keys & new_keys:

            if old_context[key] != new_context[key]:

                changes["modified"][key] = {
                    "old": old_context[key],
                    "new": new_context[key]
                }


        return changes


    # ---------------------------------------------------------
    # Record Change
    # ---------------------------------------------------------

    def record_change(
        self,
        change: ContextChange
    ):

        history = []

        if self.history_path.exists():

            with open(
                self.history_path,
                "r"
            ) as file:

                history = yaml.safe_load(file) or []


        history.append(
            {
                "change_id": change.change_id,
                "from_version": change.from_version,
                "to_version": change.to_version,
                "changes": change.changes,
                "reason": change.reason,
                "source": change.source,
                "timestamp": change.timestamp
            }
        )


        with open(
            self.history_path,
            "w"
        ) as file:

            yaml.safe_dump(
                history,
                file,
                sort_keys=False
            )


    # ---------------------------------------------------------
    # Migration
    # ---------------------------------------------------------

    def migrate_context(
        self,
        context: Dict[str, Any],
        target_version: str
    ) -> Dict[str, Any]:
        """
        Migrates context between schema versions.

        Migration rules can later be loaded from:
        context/versioning/migrations/
        """

        current_version = context.get(
            "context_version",
            "1.0.0"
        )


        if current_version == target_version:

            return context


        migrated = copy.deepcopy(context)


        # Example migration
        # v1.0.0 -> v1.1.0

        if (
            current_version == "1.0.0"
            and target_version == "1.1.0"
        ):

            if "location" in migrated:

                migrated["spatial"] = {
                    "location":
                        migrated.pop("location")
                }


        migrated["context_version"] = target_version


        self.record_change(
            ContextChange(
                change_id="AUTO-MIGRATION",
                from_version=current_version,
                to_version=target_version,
                changes={
                    "migration": True
                },
                reason="Schema migration",
                source="ContextVersionManager"
            )
        )


        return migrated


    # ---------------------------------------------------------
    # Compatibility
    # ---------------------------------------------------------

    def validate_compatibility(
        self,
        source_version: str,
        target_version: str
    ) -> bool:
        """
        Checks whether versions can interact.
        """

        source_major = int(
            source_version.split(".")[0]
        )

        target_major = int(
            target_version.split(".")[0]
        )


        # Major version changes break compatibility

        return source_major == target_major


    # ---------------------------------------------------------
    # History
    # ---------------------------------------------------------

    def get_history(
        self
    ) -> List[Dict[str, Any]]:

        if not self.history_path.exists():

            return []


        with open(
            self.history_path,
            "r"
        ) as file:

            return yaml.safe_load(file) or []
