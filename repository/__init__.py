# repository/__init__.py
"""
CAMEAL Repository Layer – Public API entry point.

This package provides governed storage, retrieval, lineage, and lifecycle management
for all information assets used by CAMEAL decision‑support capabilities.

The public API is exposed via `api.py`. Use:

    from repository import RawRepository, EvidenceRepository, ...
    from repository.asset_repository.legacy import RepositoryEvent, RawDocumentCreated
    from repository.asset_repository.legacy import StorageProvider
"""

# Core foundation
from .base import Repository
from .models import BaseEntity, EntityStatus
from .exceptions import (
    RepositoryError,
    EntityNotFoundError,
    DuplicateEntityError,
    ValidationError,
    StorageError,
    SearchError,
)

# Version
__version__ = "1.0.0"

# Public API (re‑exported from api.py)
from .api import *
