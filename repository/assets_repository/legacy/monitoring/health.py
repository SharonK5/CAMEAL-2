# repository/foundation/monitoring/health.py
"""
Health checks for repositories.
"""

from typing import Dict, Any, Optional
from ..base import Repository
from ..models import HealthStatus


def check_repository_health(
    repo: Repository,
    repo_name: str,
    details: Optional[Dict[str, Any]] = None
) -> Dict[str, Any]:
    """
    Check the health of a repository and return a structured report.

    Args:
        repo: The repository instance.
        repo_name: A human‑readable name for the repository.
        details: Optional additional details to include.

    Returns:
        A dictionary containing health status and details.
    """
    try:
        status = repo.health()
        result = {
            "repository": repo_name,
            "status": status.value,
            "healthy": status == HealthStatus.HEALTHY,
        }
        if details:
            result["details"] = details
        return result
    except Exception as e:
        return {
            "repository": repo_name,
            "status": "unhealthy",
            "healthy": False,
            "error": str(e),
        }


def aggregate_health(
    checks: Dict[str, Dict[str, Any]]
) -> Dict[str, Any]:
    """
    Aggregate multiple health checks into a single report.

    Args:
        checks: A dictionary mapping component name to health report.

    Returns:
        A summary dictionary with overall health status.
    """
    healthy = all(c.get("healthy", False) for c in checks.values())
    status = "healthy" if healthy else "unhealthy"
    return {
        "status": status,
        "components": checks,
    }
