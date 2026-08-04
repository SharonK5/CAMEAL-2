# repository/monitoring/health.py
from typing import Dict, Any
from ..base import Repository


def check_repository_health(repo: Repository, repo_name: str) -> Dict[str, Any]:
    """
    Check the health of a repository and return a structured report.

    Args:
        repo: The repository instance.
        repo_name: A human‑readable name for the repository.

    Returns:
        A dictionary containing health status and details.
    """
    try:
        status = repo.health()
        return {
            "repository": repo_name,
            "status": status.value,
            "healthy": status == HealthStatus.HEALTHY,
        }
    except Exception as e:
        return {
            "repository": repo_name,
            "status": "unhealthy",
            "error": str(e),
        }
