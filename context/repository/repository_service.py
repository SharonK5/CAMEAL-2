"""
Repository Service – high-level façade for context persistence.
"""

from typing import Optional, List, Dict, Any
from pathlib import Path

from .context_repository import ContextRepository
from .config import RepositoryConfig
from .factory import RepositoryFactory
from context.manager.context_snapshot import ContextSnapshot


class RepositoryService:
    def __init__(self, repository: ContextRepository, config: Optional[RepositoryConfig] = None):
        self.repo = repository
        self.config = config or RepositoryConfig()

    # -------------------------------------------------------------------------
    # Context (current) operations
    # -------------------------------------------------------------------------

    def save_context(self, context_id: str, context: Dict[str, Any], version: str = "1.0.0") -> None:
        """Save the current context for a given ID."""
        self.repo.save(context_id, context, version)

    def load_context(self, context_id: str) -> Optional[Dict[str, Any]]:
        """Load the current context for a given ID."""
        return self.repo.load(context_id)

    def update_context(self, context_id: str, context: Dict[str, Any], version: str) -> None:
        """Update the current context (creates a new version)."""
        self.repo.update(context_id, context, version)

    def delete_context(self, context_id: str) -> None:
        """Delete all records for a context ID."""
        self.repo.delete(context_id)

    def context_exists(self, context_id: str) -> bool:
        """Check if a context exists."""
        return self.repo.exists(context_id)

    def list_versions(self, context_id: str) -> List[str]:
        """List all version strings for a context ID."""
        return self.repo.list_versions(context_id)

    # -------------------------------------------------------------------------
    # Snapshot operations
    # -------------------------------------------------------------------------

    def save_snapshot(self, snapshot: ContextSnapshot) -> None:
        """Save an immutable snapshot (versioned)."""
        self.repo.save_snapshot(snapshot)

    def load_snapshot(self, context_id: str, version: str) -> Optional[ContextSnapshot]:
        """Load a specific snapshot by version."""
        return self.repo.load_snapshot(context_id, version)

    # -------------------------------------------------------------------------
    # Lifecycle operations
    # -------------------------------------------------------------------------

    def archive_context(self, context_id: str) -> None:
        """Mark a context as archived (soft delete)."""
        self.repo.archive(context_id)

    # -------------------------------------------------------------------------
    # Policy helpers (used by manager)
    # -------------------------------------------------------------------------

    def should_store(self, is_valid: bool) -> bool:
        """
        Determine whether a context should be stored based on validation status.
        """
        if is_valid:
            return True
        return self.config.validation.store_invalid_contexts

    def should_archive(self, created_at: str) -> bool:
        """
        Determine whether a context should be archived based on its age.
        (Simplified – actual implementation would parse dates and compare.)
        """
        if not self.config.lifecycle.auto_archive:
            return False
        # In production, you'd parse `created_at` and compare with today.
        # For now, always return False to avoid accidental archiving in tests.
        return False


# -------------------------------------------------------------------------
# Factory function
# -------------------------------------------------------------------------

def create_repository_service(config_path: Path) -> RepositoryService:
    """
    Load configuration and create a RepositoryService instance.

    Args:
        config_path: Path to the repository configuration YAML file.

    Returns:
        RepositoryService instance.
    """
    config = RepositoryConfig.from_yaml(config_path)
    repo = RepositoryFactory.create(config, config_path.parent)
    return RepositoryService(repo, config)
