"""
Policy loading service.

Responsible for converting YAML policy
configuration into Policy objects.
"""

from __future__ import annotations

from pathlib import Path
from typing import List

import yaml

from ingestion.models.policy import Policy, PolicySpec


class PolicyLoader:
    """
    Loads YAML policy definitions.

    Responsibilities:
    - read YAML files
    - create PolicySpec metadata
    - create immutable Policy objects

    Does NOT:
    - register policies
    - apply policies
    - execute policies
    """

    def load_file(
        self,
        path: Path,
    ) -> Policy:
        """
        Load one YAML policy file.
        """

        if not path.exists():
            raise FileNotFoundError(
                f"Policy file not found: {path}"
            )

        data = yaml.safe_load(
            path.read_text()
        ) or {}

        version = str(
            data.get(
                "version",
                "1.0",
            )
        )

        spec = PolicySpec(
            name=path.stem,
            version=version,
            file=str(path),
            required=True,
        )

        return Policy(
            name=path.stem,
            spec=spec,
            data=data,
        )


    def load_directory(
        self,
        directory: Path,
    ) -> List[Policy]:
        """
        Load all YAML policies from a directory.
        """

        if not directory.exists():
            raise FileNotFoundError(
                f"Policy directory not found: {directory}"
            )

        policies: List[Policy] = []

        for path in sorted(
            directory.glob("*.yaml")
        ):
            policies.append(
                self.load_file(path)
            )

        return policies
