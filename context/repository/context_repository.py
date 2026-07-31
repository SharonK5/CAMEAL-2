from abc import ABC, abstractmethod
from typing import Optional, List, Dict, Any
from context.manager.context_snapshot import ContextSnapshot


class ContextRepository(ABC):
    @abstractmethod
    def save(self, context_id: str, context: Dict[str, Any], version: str = "1.0.0") -> None:
        """Save a context (current version)."""
        pass

    @abstractmethod
    def load(self, context_id: str) -> Optional[Dict[str, Any]]:
        """Load the current context for a given ID."""
        pass

    @abstractmethod
    def update(self, context_id: str, context: Dict[str, Any], version: str) -> None:
        """Update the current context and create a new version."""
        pass

    @abstractmethod
    def delete(self, context_id: str) -> None:
        """Delete all records for a context ID."""
        pass

    @abstractmethod
    def exists(self, context_id: str) -> bool:
        """Check if a context exists."""
        pass

    @abstractmethod
    def list_versions(self, context_id: str) -> List[str]:
        """List all version strings for a context ID."""
        pass

    @abstractmethod
    def save_snapshot(self, snapshot: ContextSnapshot) -> None:
        """Save an immutable snapshot (versioned)."""
        pass

    @abstractmethod
    def load_snapshot(self, context_id: str, version: str) -> Optional[ContextSnapshot]:
        """Load a specific snapshot by version."""
        pass

    @abstractmethod
    def archive(self, context_id: str) -> None:
        """Mark a context as archived (soft delete)."""
        pass
