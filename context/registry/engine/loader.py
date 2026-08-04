"""
context/registry/engine/loader.py

Abstract Registry Loader
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Dict, Any


class RegistryLoader(ABC):
    """
    Base class for all registry loaders.
    """

    @abstractmethod
    def load(self) -> Dict[str, Dict[str, Any]]:
        """
        Load all registries.

        Returns
        -------
        Dict[str, Dict]
        """
        raise NotImplementedError

    @abstractmethod
    def registry_exists(self, name: str) -> bool:
        raise NotImplementedError

    @abstractmethod
    def available_registries(self):
        raise NotImplementedError
