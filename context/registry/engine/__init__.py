"""
CAMEAL Context Registry Engine

Provides registry loading, indexing, resolution,
hierarchy traversal, querying, and version management.
"""

from .registry_engine import RegistryEngine
from .exceptions import (
    RegistryError,
    RegistryNotFoundError,
    RegistryVersionError,
    RegistryResolutionError,
)

__all__ = [
    "RegistryEngine",
    "RegistryError",
    "RegistryNotFoundError",
    "RegistryVersionError",
    "RegistryResolutionError",
]
