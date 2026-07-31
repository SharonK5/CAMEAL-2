"""
Central Registry Service for CAMEAL context.

Loads registry YAMLs and provides methods to query entities, parents, children, etc.
"""

import yaml
from pathlib import Path
from typing import Dict, Any, Optional, List, Set


class RegistryService:
    """
    Loads and provides access to all registry data.
    """

    def __init__(self, registry_directory: Path):
        self.registry_directory = registry_directory
        self._data: Dict[str, Dict[str, Any]] = {}
        self._dimensions: Dict[str, Dict[str, Any]] = {}
        self._load_all()

    def _load_all(self):
        """Load all YAML files in the registry directory."""
        for file in self.registry_directory.glob("*.yaml"):
            with open(file, "r", encoding="utf-8") as f:
                data = yaml.safe_load(f)
                if data:
                    # Assume each file contains a 'registry' key
                    registry_entries = data.get("registry", {})
                    dimension = file.stem  # e.g., spatial, temporal, ...
                    self._dimensions[dimension] = registry_entries
                    # Flatten into global data
                    for key, value in registry_entries.items():
                        # Ensure each entry has at least parent and children
                        if "parent" not in value:
                            value["parent"] = None
                        if "children" not in value:
                            value["children"] = []
                        self._data[key] = value

    def get_dimension(self, dimension: str) -> Dict[str, Any]:
        """Get registry entries for a specific dimension."""
        return self._dimensions.get(dimension, {})

    def get_entity(self, entity_id: str) -> Optional[Dict[str, Any]]:
        """Get metadata for a single entity by its canonical ID."""
        return self._data.get(entity_id)

    def has_entity(self, entity_id: str) -> bool:
        return entity_id in self._data

    def get_parent(self, entity_id: str) -> Optional[str]:
        entry = self._data.get(entity_id)
        return entry.get("parent") if entry else None

    def get_children(self, entity_id: str) -> List[str]:
        entry = self._data.get(entity_id)
        return entry.get("children", []) if entry else []

    def get_ancestors(self, entity_id: str) -> List[str]:
        """Return all ancestors (from immediate to root)."""
        ancestors = []
        current = entity_id
        while True:
            parent = self.get_parent(current)
            if not parent:
                break
            ancestors.append(parent)
            current = parent
        return ancestors

    def is_contained_in(self, parent: str, child: str) -> bool:
        """Check if child is within parent (direct or transitive)."""
        if parent == child:
            return True
        ancestors = self.get_ancestors(child)
        return parent in ancestors
