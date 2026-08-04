"""
Pipeline Builder

Compiles workflow definitions into immutable execution plans.
"""

from __future__ import annotations

from .execution_plan import ExecutionPlan
from .dependency_resolver import DependencyResolver


class PipelineBuilder:

    def __init__(
        self,
        dependency_resolver: DependencyResolver
    ):

        self.dependency_resolver = (
            dependency_resolver
        )


    def build(
        self,
        workflow: dict
    ) -> ExecutionPlan:
        """
        Compile workflow definition.
        """

        ordered = (
            self.dependency_resolver.resolve(
                workflow["stages"]
            )
        )

        dependency_map = {}

        for stage in workflow["stages"]:

            dependency_map[
                stage["id"]
            ] = stage.get(
                "depends_on",
                []
            )

        return ExecutionPlan(

            operation=workflow["operation"],

            workflow_id=workflow["id"],

            workflow_version=workflow.get(
                "version",
                "1.0.0"
            ),

            execution_mode=workflow.get(
                "execution_mode",
                "sequential"
            ),

            stages=ordered,

            dependencies=dependency_map,

            metadata=workflow.get(
                "metadata",
                {}
            )
        )
