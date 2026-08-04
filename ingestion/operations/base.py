# ingestion/operations/base.py

from __future__ import annotations

from ingestion.context.execution_context import ExecutionContext


class BaseIngestionOperation:
    """
    Base class for ingestion entry operations.

    Responsibilities:
    - accept IngestionRequest
    - create ExecutionContext
    - delegate execution to runtime

    Does NOT:
    - resolve policies
    - resolve pipelines
    - execute stages
    """

    workflow: str | None = None


    def __init__(
        self,
        runtime_executor,
    ):
        self.runtime_executor = runtime_executor


    def execute_pipeline(
        self,
        request,
    ):
        """
        Execute the configured workflow.
        """

        if not self.workflow:
            raise ValueError(
                "Operation workflow is not defined"
            )


        context = ExecutionContext(
            request
        )


        return self.runtime_executor.execute(
            workflow_name=self.workflow,
            context=context,
        )
