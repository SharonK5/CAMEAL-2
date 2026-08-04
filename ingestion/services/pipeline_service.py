# ingestion/services/pipeline_service.py

from __future__ import annotations

from typing import List


class PipelineService:
    """
    Resolves workflow definitions into executable pipelines.

    Responsibilities:
    - resolve workflow metadata
    - load referenced policy
    - resolve pipeline definition
    - return ordered stage names

    Does NOT:
    - execute stages
    - instantiate stages
    - contain ingestion rules
    """


    def __init__(
        self,
        workflow_registry,
        policy_registry,
    ):

        self.workflow_registry = workflow_registry
        self.policy_registry = policy_registry



    def resolve_stages(
        self,
        workflow_name: str,
    ) -> List[str]:
        """
        Resolve workflow -> pipeline -> stages.
        """


        workflow = (
            self.workflow_registry
            .resolve_workflow(
                workflow_name
            )
        )


        policy = (
            self.policy_registry
            .get_policy(
                workflow.policy
            )
        )


        if not policy:

            raise ValueError(
                f"Policy '{workflow.policy}' not found."
            )


        pipelines = policy.get(
            "pipelines",
            {}
        )


        pipeline = pipelines.get(
            workflow.pipeline
        )


        if pipeline is None:

            raise ValueError(
                f"Pipeline '{workflow.pipeline}' "
                f"not found in policy '{workflow.policy}'."
            )


        stages = pipeline.get(
            "stages",
            []
        )


        if not stages:

            raise ValueError(
                f"Pipeline '{workflow.pipeline}' "
                "contains no stages."
            )


        return stages
