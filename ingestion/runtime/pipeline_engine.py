"""
Runtime Pipeline Engine

Executes workflow-defined ingestion pipelines.

Responsibilities:
- resolve workflow stage sequences
- instantiate stages
- execute stages
- preserve execution context

Does NOT:
- define pipeline order
- contain business rules
- load policies
"""

from __future__ import annotations

import logging

from ingestion.exceptions.stage_exceptions import StageExecutionError


logger = logging.getLogger(__name__)


class PipelineEngine:
    """
    Generic ingestion pipeline executor.
    """

    def __init__(
        self,
        stage_registry,
        pipeline_service,
    ):
        self.stage_registry = stage_registry
        self.pipeline_service = pipeline_service


    def run(
        self,
        workflow_name: str,
        context,
    ):

        stages = self.pipeline_service.resolve_stages(
            workflow_name
        )


        logger.info(
            "Resolved workflow '%s': %s",
            workflow_name,
            stages,
        )


        for stage_name in stages:

            try:

                stage = (
                    self.stage_registry
                    .instantiate(stage_name)
                )


                logger.info(
                    "Executing stage: %s",
                    stage_name,
                )


                context = self._execute_stage(
                    stage,
                    context,
                )


                if hasattr(
                    context,
                    "mark_completed",
                ):
                    context.mark_completed(
                        stage_name
                    )


            except Exception as exc:

                logger.exception(
                    "Stage failed: %s",
                    stage_name,
                )

                if hasattr(
                    context,
                    "add_error",
                ):
                    context.add_error(
                        f"{stage_name}: {exc}"
                    )

                raise StageExecutionError(
                    f"Stage '{stage_name}' failed: {exc}"
                ) from exc


        return context



    def _execute_stage(
        self,
        stage,
        context,
    ):
        """
        Compatibility adapter.

        Supports both:
        - new BaseStage.execute()
        - legacy process()
        """


        if hasattr(
            stage,
            "execute",
        ):

            return stage.execute(
                context
            )


        if hasattr(
            stage,
            "process",
        ):

            return stage.process(
                context
            )


        raise TypeError(
            f"Stage {stage.__class__.__name__} "
            "has neither execute() nor process()"
        )
