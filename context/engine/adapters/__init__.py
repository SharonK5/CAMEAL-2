"""
CAMEAL Context Engine Adapters

Provides standardized integration interfaces between the Context Engine
and external repositories, registries, and services.

Adapters translate external data into the internal CAMEAL Context Model
while maintaining loose coupling between components.

Available Adapters:
    - BaseAdapter
    - AssetAdapter
    - KnowledgeAdapter
    - CatalogAdapter
    - SourceAdapter
    - QueryAdapter
    - ContextAdapter
    - RegistryAdapter
    - OntologyAdapter
"""

from .base_adapter import BaseAdapter
from .asset_adapter import AssetAdapter
from .knowledge_adapter import KnowledgeAdapter
from .catalog_adapter import CatalogAdapter
from .source_adapter import SourceAdapter
from .query_adapter import QueryAdapter
from .context_adapter import ContextAdapter
from .registry_adapter import RegistryAdapter
from .ontology_adapter import OntologyAdapter

__all__ = [
    "BaseAdapter",
    "AssetAdapter",
    "KnowledgeAdapter",
    "CatalogAdapter",
    "SourceAdapter",
    "QueryAdapter",
    "ContextAdapter",
    "RegistryAdapter",
    "OntologyAdapter",
]

__version__ = "1.0.0"
