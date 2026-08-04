"""
CAMEAL Context Migration

Version:
    1.0.0 -> 1.1.0

Changes:
    - Introduces spatial object
    - Separates location from geography
"""


def migrate(context: dict) -> dict:
    """
    Upgrade context from v1.0.0 to v1.1.0
    """

    migrated = context.copy()


    # Old structure

    if "location" in migrated:

        migrated["spatial"] = {

            "location":
                migrated.pop("location")

        }


    migrated["context_version"] = "1.1.0"


    return migrated
