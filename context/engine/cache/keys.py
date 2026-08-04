"""
CAMEAL Context Cache Key Management

Creates deterministic identifiers for cached contexts.
"""


def generate_context_key(
    object_type: str,
    object_id: str,
    version: str = "latest"
) -> str:

    return (
        f"context:"
        f"{object_type}:"
        f"{object_id}:"
        f"{version}"
    )


def generate_asset_key(
    asset_id: str,
    version: str = "latest"
):

    return generate_context_key(
        "asset",
        asset_id,
        version
    )


def generate_query_key(
    query_id: str,
    version: str = "latest"
):

    return generate_context_key(
        "query",
        query_id,
        version
    )


def generate_decision_key(
    decision_id: str,
    version: str = "latest"
):

    return generate_context_key(
        "decision",
        decision_id,
        version
    )
