"""
context/registry/engine/yaml_loader.py

YAML Registry Loader
"""

from __future__ import annotations

from pathlib import Path
from typing import Dict, Any

import yaml

from .loader import RegistryLoader


class RegistryLoaderError(Exception):
    """Base loader exception."""


class RegistryDirectoryNotFound(RegistryLoaderError):
    pass


class RegistryParseError(RegistryLoaderError):
    pass


class RegistryStructureError(RegistryLoaderError):
    pass


class YAMLRegistryLoader(RegistryLoader):
    """
    Loads registry definitions from YAML files.

    Expected layout:

    registry/
        spatial.yaml
        temporal.yaml
        jurisdictional.yaml
        institutional.yaml
        operational.yaml
        environmental.yaml
    """

    REQUIRED_FIELDS = (
        "version",
        "description",
        "registry",
    )

    def __init__(self, directory):

        self.directory = Path(directory)

    # ----------------------------------------------------

    def load(self) -> Dict[str, Dict[str, Any]]:

        if not self.directory.exists():

            raise RegistryDirectoryNotFound(
                f"Directory not found: {self.directory}"
            )

        registries = {}

        for file in sorted(self.directory.glob("*.yaml")):

            registries[file.stem] = self._load_file(file)

        return registries

    # ----------------------------------------------------

    def _load_file(self, file: Path):

        try:

            with open(file, "r", encoding="utf-8") as stream:

                registry = yaml.safe_load(stream)

        except yaml.YAMLError as exc:

            raise RegistryParseError(
                f"Could not parse {file.name}"
            ) from exc

        if registry is None:

            raise RegistryStructureError(
                f"{file.name} is empty."
            )

        self._validate_structure(file.name, registry)

        return registry

    # ----------------------------------------------------

    def _validate_structure(self, filename, registry):

        missing = [
            field
            for field in self.REQUIRED_FIELDS
            if field not in registry
        ]

        if missing:

            raise RegistryStructureError(
                f"{filename} missing fields: {missing}"
            )

        if not isinstance(registry["registry"], dict):

            raise RegistryStructureError(
                f"{filename}: registry must be a mapping."
            )

    # ----------------------------------------------------

    def registry_exists(self, name):

        return (
            self.directory /
            f"{name}.yaml"
        ).exists()

    # ----------------------------------------------------

    def available_registries(self):

        return sorted(
            p.stem
            for p in self.directory.glob("*.yaml")
        )

    # ----------------------------------------------------

    def reload(self):

        """
        Convenience method.

        Future implementations can invalidate cache,
        reload Git repositories,
        refresh remote registries, etc.
        """

        return self.load()
