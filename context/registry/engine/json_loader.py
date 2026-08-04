"""
context/registry/engine/json_loader.py

JSON Registry Loader

Loads registry definitions stored as JSON files.
Implements the RegistryLoader interface.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

from .loader import RegistryLoader


class RegistryLoaderError(Exception):
    """Base loader exception."""


class RegistryDirectoryNotFound(RegistryLoaderError):
    """Raised when the registry directory does not exist."""


class RegistryParseError(RegistryLoaderError):
    """Raised when a JSON file cannot be parsed."""


class RegistryStructureError(RegistryLoaderError):
    """Raised when a registry does not conform to the required structure."""


class JSONRegistryLoader(RegistryLoader):
    """
    Loads registry definitions from JSON files.

    Expected layout

    registry/
        spatial.json
        temporal.json
        jurisdictional.json
        institutional.json
        operational.json
        environmental.json
    """

    REQUIRED_FIELDS = (
        "version",
        "description",
        "registry",
    )

    def __init__(self, directory: str | Path):

        self.directory = Path(directory)

    # ------------------------------------------------------------------

    def load(self) -> Dict[str, Dict[str, Any]]:
        """
        Load all registry JSON files.
        """

        if not self.directory.exists():

            raise RegistryDirectoryNotFound(
                f"Directory not found: {self.directory}"
            )

        registries = {}

        for file in sorted(self.directory.glob("*.json")):

            registries[file.stem] = self._load_file(file)

        return registries

    # ------------------------------------------------------------------

    def _load_file(self, file: Path) -> Dict[str, Any]:

        try:

            with open(file, "r", encoding="utf-8") as stream:

                registry = json.load(stream)

        except json.JSONDecodeError as exc:

            raise RegistryParseError(
                f"Could not parse {file.name}"
            ) from exc

        if registry is None:

            raise RegistryStructureError(
                f"{file.name} is empty."
            )

        self._validate_structure(file.name, registry)

        return registry

    # ------------------------------------------------------------------

    def _validate_structure(
        self,
        filename: str,
        registry: Dict[str, Any],
    ) -> None:

        missing = [
            field
            for field in self.REQUIRED_FIELDS
            if field not in registry
        ]

        if missing:

            raise RegistryStructureError(
                f"{filename} missing required fields: "
                f"{', '.join(missing)}"
            )

        if not isinstance(registry["registry"], dict):

            raise RegistryStructureError(
                f"{filename}: 'registry' must be an object."
            )

    # ------------------------------------------------------------------

    def registry_exists(self, name: str) -> bool:

        return (
            self.directory /
            f"{name}.json"
        ).exists()

    # ------------------------------------------------------------------

    def available_registries(self):

        return sorted(
            p.stem
            for p in self.directory.glob("*.json")
        )

    # ------------------------------------------------------------------

    def reload(self):

        """
        Reload all registries.

        Future implementations may refresh caches
        or reload remote sources.
        """

        return self.load()

    # ------------------------------------------------------------------

    @property
    def loader_name(self) -> str:

        return "json"

    # ------------------------------------------------------------------

    @property
    def supported_extensions(self):

        return (".json",)
