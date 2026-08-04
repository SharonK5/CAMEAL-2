"""
Runtime Executor

Coordinates ingestion execution.

Responsibilities:
- resolve workflows
- create execution context
- inject runtime services
- delegate execution to PipelineEngine

Does NOT:
- define pipeline order
- define ingestion policies
- execute stages directly
"""

from __future__ import annotations

from ingestion.models import (
    IngestionRequest,
    IngestionResult,
)

from ingestion.context.execution_context import ExecutionContext


class RuntimeExecutor:
    """
    Top-level ingestion runtime coordinator.
    """


    def __init__(
        self,
        registries,
        pipeline_engine,
    ):
        """
        Parameters
        ----------
        registries:
            IngestionRegistryManager

        pipeline_engine:
            Pipeline execution engine
        """

        self.registries = registries

        self.pipeline_engine = pipeline_engine



    def _build_services(self):
        """
        Build dependency injection container
        for execution stages.

        Stages consume these through:

            context.get_service("parser")
            context.get_service("policy")

        """

        return {

            "stage":
                self.registries.stage,

            "workflow":
                self.registries.workflow,

            "operation":
                self.registries.operation,

            "policy":
                self.registries.policy,

            "provider":
                self.registries.provider,

            "parser":
                self.registries.parser,

            "capability":
                self.registries.capability,

            "validator":
                self.registries.validator,

            "schema":
                self.registries.schema,

            "artifact":
                self.registries.artifact,

        }



    def execute(
        self,
        workflow_name: str,
        context: ExecutionContext,
    ) -> ExecutionContext:
        """
        Execute workflow through pipeline engine.
        """

        return self.pipeline_engine.run(
            workflow_name,
            context,
        )



    def execute_and_return_result(
        self,
        workflow_name: str,
        request: IngestionRequest,
    ) -> IngestionResult:
        """
        Execute ingestion and return public result.
        """


        context = ExecutionContext(
            request=request,
            services=self._build_services(),
        )


        try:

            context = self.execute(
                workflow_name,
                context,
            )


            return IngestionResult(

                success=True,

                artifact_ids=[

                    context.artifact.id

                ]
                if context.artifact
                else [],


                warnings=getattr(
                    context,
                    "warnings",
                    [],
                ),

            )


        except Exception as exc:


            return IngestionResult(

                success=False,

                errors=[
                    str(exc)
                ],

            )
