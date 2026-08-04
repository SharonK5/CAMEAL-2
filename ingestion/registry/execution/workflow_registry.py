from __future__ import annotations

from typing import Optional

from core.registry import (
    BaseRegistry,
    RegistryCategory,
    RegistryInfo,
)

from ingestion.models.workflow import WorkflowDefinition


class WorkflowRegistry(
    BaseRegistry[WorkflowDefinition]
):

    def __init__(
        self,
        info: RegistryInfo | None = None,
    ):

        if info is None:

            info = RegistryInfo(
                name="workflow",
                category=RegistryCategory.EXECUTION,
                version="1.0",
                owner="ingestion",
                description="Declarative workflows.",
            )

        super().__init__(info)

    def register_workflow(
        self,
        workflow: WorkflowDefinition,
        version: str | None = None,
        replace: bool = False,
    ):

        self.register(
            name=workflow.name,
            item=workflow,
            version=version or workflow.version,
            replace=replace,
        )

    def resolve_workflow(
        self,
        name: str,
        version: Optional[str] = None,
    ) -> WorkflowDefinition:

        return self.resolve(name, version)
