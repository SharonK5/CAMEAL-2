"""
Workflow Registry

Caches validated workflow definitions.
"""

from typing import Dict


class WorkflowRegistry:

    def __init__(self):

        self._workflows: Dict[str, Dict] = {}

    def register(
        self,
        workflow: Dict
    ) -> None:

        workflow_id = workflow["workflow"]

        if workflow_id in self._workflows:

            raise ValueError(
                f"Workflow '{workflow_id}' already exists."
            )

        self._workflows[
            workflow_id
        ] = workflow

    def resolve(
        self,
        workflow_name: str
    ) -> Dict:

        if workflow_name not in self._workflows:

            raise KeyError(
                f"Workflow '{workflow_name}' not registered."
            )

        return self._workflows[
            workflow_name
        ]

    def exists(
        self,
        workflow_name: str
    ) -> bool:

        return workflow_name in self._workflows

    def list(self):

        return sorted(
            self._workflows.keys()
        )
