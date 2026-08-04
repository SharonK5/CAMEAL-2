"""
Workflow Loader

Loads workflow definitions from YAML files.
"""

from pathlib import Path
from typing import Dict

import yaml


class WorkflowLoader:
    """Loads workflow definitions."""

    def __init__(self, workflow_directory: str):

        self.workflow_directory = Path(workflow_directory)

    def load(self, workflow_name: str) -> Dict:

        workflow_file = (
            self.workflow_directory /
            f"{workflow_name}.yaml"
        )

        if not workflow_file.exists():
            raise FileNotFoundError(
                f"Workflow '{workflow_name}' not found."
            )

        with workflow_file.open(
            "r",
            encoding="utf-8"
        ) as stream:

            return yaml.safe_load(stream)

    def available(self):

        return sorted(
            file.stem
            for file in self.workflow_directory.glob("*.yaml")
        )
