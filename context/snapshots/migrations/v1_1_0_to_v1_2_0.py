"""
CAMEAL Context Migration

Migration:
    v1.1.0 -> v1.2.0

Purpose:
    Upgrade context objects to support:
        - Environmental extensions
        - Context confidence scoring
        - Provenance tracking
        - Structured institutional entities

Compatibility:
    Backward compatible with v1.x schemas
"""

from datetime import datetime, timezone
from copy import deepcopy


SOURCE_VERSION = "1.1.0"
TARGET_VERSION = "1.2.0"


def migrate(context: dict) -> dict:
    """
    Migrates a context object from v1.1.0 to v1.2.0.

    Args:
        context:
            Existing CAMEAL context object

    Returns:
        Migrated context object
    """

    migrated = deepcopy(context)


    # -------------------------------------------------
    # 1. Validate source version
    # -------------------------------------------------

    current_version = migrated.get(
        "context_version"
    )

    if current_version != SOURCE_VERSION:

        raise ValueError(
            f"Expected {SOURCE_VERSION}, "
            f"received {current_version}"
        )


    # -------------------------------------------------
    # 2. Add environmental extension container
    # -------------------------------------------------

    if "environmental" not in migrated:

        migrated["environmental"] = {

            "enabled": False,

            "conditions": {}

        }


    # -------------------------------------------------
    # 3. Add context confidence model
    # -------------------------------------------------

    if "confidence" not in migrated:

        migrated["confidence"] = {

            "overall": None,

            "dimensions": {},

            "calculated_at":
                datetime.now(
                    timezone.utc
                ).isoformat()

        }


    # -------------------------------------------------
    # 4. Add provenance tracking
    # -------------------------------------------------

    if "provenance" not in migrated:

        migrated["provenance"] = {

            "created_by":
                "context_migration",

            "migration":

                f"{SOURCE_VERSION}_to_{TARGET_VERSION}",

            "timestamp":
                datetime.now(
                    timezone.utc
                ).isoformat()

        }


    # -------------------------------------------------
    # 5. Normalize institutional ownership
    # -------------------------------------------------

    institutional = migrated.get(
        "institutional"
    )


    if institutional:

        owner = institutional.get(
            "owner"
        )


        if isinstance(owner, str):

            institutional["owner"] = {

                "name": owner,

                "type": "unknown"

            }


    # -------------------------------------------------
    # 6. Update schema version
    # -------------------------------------------------

    migrated["context_version"] = TARGET_VERSION


    # -------------------------------------------------
    # 7. Record migration metadata
    # -------------------------------------------------

    migrated["_migration"] = {

        "from":

            SOURCE_VERSION,

        "to":

            TARGET_VERSION,

        "executed_at":

            datetime.now(
                timezone.utc
            ).isoformat()

    }


    return migrated
