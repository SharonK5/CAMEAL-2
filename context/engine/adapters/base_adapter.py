"""
Base Adapter Contract

Defines the standard interface for all Context Engine adapters.

All adapters are responsible for translating between external
repositories/services and the internal CAMEAL Context Model.

Author: CAMEAL
Version: 1.0.0
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional


class BaseAdapter(ABC):
    """Abstract base class for all Context Engine adapters."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Unique adapter name."""
        pass

    @property
    @abstractmethod
    def version(self) -> str:
        """Adapter version."""
        pass

    @property
    @abstractmethod
    def supported_types(self) -> List[str]:
        """Supported object/resource types."""
        pass

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------

    @abstractmethod
    def connect(self) -> bool:
        """Initialize adapter connection."""
        pass

    @abstractmethod
    def disconnect(self) -> None:
        """Cleanly release resources."""
        pass

    @abstractmethod
    def health_check(self) -> Dict[str, Any]:
        """Return adapter health status."""
        pass

    # ------------------------------------------------------------------
    # Retrieval
    # ------------------------------------------------------------------

    @abstractmethod
    def fetch(self, identifier: str) -> Optional[Dict[str, Any]]:
        """Retrieve an object from the external system."""
        pass

    @abstractmethod
    def exists(self, identifier: str) -> bool:
        """Determine whether an object exists."""
        pass

    # ------------------------------------------------------------------
    # Validation
    # ------------------------------------------------------------------

    @abstractmethod
    def validate(self, data: Dict[str, Any]) -> bool:
        """Validate external data."""
        pass

    # ------------------------------------------------------------------
    # Transformation
    # ------------------------------------------------------------------

    @abstractmethod
    def transform(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Transform external data into the internal
        CAMEAL Context Model.
        """
        pass

    @abstractmethod
    def enrich(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Enrich an existing context object."""
        pass

    # ------------------------------------------------------------------
    # Synchronization
    # ------------------------------------------------------------------

    @abstractmethod
    def synchronize(self) -> None:
        """Synchronize with the external repository/service."""
        pass

    # ------------------------------------------------------------------
    # Metadata
    # ------------------------------------------------------------------

    @abstractmethod
    def capabilities(self) -> Dict[str, Any]:
        """Describe adapter capabilities."""
        pass
