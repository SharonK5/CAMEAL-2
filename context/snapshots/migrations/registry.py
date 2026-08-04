"""
Context Migration Registry

Loads available context migrations.
"""

from importlib import import_module


MIGRATIONS = {

    ("1.0.0", "1.1.0"):
        "context.versioning.migrations.v1_0_0_to_v1_1_0",

}



def get_migration(
    source_version: str,
    target_version: str
):

    key = (
        source_version,
        target_version
    )


    module_path = MIGRATIONS.get(key)


    if not module_path:

        raise ValueError(
            f"No migration found: {key}"
        )


    return import_module(
        module_path
    ).migrate
