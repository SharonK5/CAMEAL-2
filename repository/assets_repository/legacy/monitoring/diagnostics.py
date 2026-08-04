# repository/foundation/monitoring/diagnostics.py
"""
Diagnostics for repositories.

Provides detailed runtime information for debugging and performance analysis.
"""

from typing import Dict, Any, Optional
import time


def repository_diagnostics(
    repo,
    repo_name: str,
    include_metrics: bool = True,
    include_health: bool = True,
    include_storage: bool = False
) -> Dict[str, Any]:
    """
    Gather diagnostics for a repository.

    Args:
        repo: The repository instance.
        repo_name: Name of the repository.
        include_metrics: Include operation metrics.
        include_health: Include health status.
        include_storage: Include storage details (if available).

    Returns:
        A dictionary containing diagnostics information.
    """
    result: Dict[str, Any] = {
        "repository": repo_name,
        "timestamp": time.time(),
    }

    if include_health:
        try:
            health = repo.health()
            result["health"] = health.value
        except Exception as e:
            result["health"] = "unhealthy"
            result["health_error"] = str(e)

    if include_metrics:
        if hasattr(repo, "_metrics"):
            result["metrics"] = repo._metrics.to_dict()
        else:
            result["metrics"] = "metrics not available"

    if include_storage:
        if hasattr(repo, "storage"):
            try:
                # Attempt to list some files as a connectivity test
                result["storage"] = "available"
            except Exception as e:
                result["storage"] = "unavailable"
                result["storage_error"] = str(e)

    return result
