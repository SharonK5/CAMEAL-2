"""
Dispatcher

Executes execution plans.
"""

from __future__ import annotations

from .execution_result import ExecutionResult


class Dispatcher:

    def __init__(
        self,
        stage_registry,
        event_dispatcher=None
    ):

        self.stage_registry = stage_registry

        self.events = event_dispatcher


    def execute(
        self,
        plan,
        state
    ) -> ExecutionResult:

        state.status = "RUNNING"

        total = len(plan.stages)

        for index, stage_name in enumerate(
            plan.stages,
            start=1
        ):

            stage = (
                self.stage_registry.resolve(
                    stage_name
                )
            )

            state.set_stage(stage_name)

            if self.events:

                self.events.publish(
                    "StageStarted",
                    stage_name
                )

            try:

                stage.execute(state)

                state.complete_stage(
                    stage_name
                )

                state.update_progress(
                    index,
                    total
                )

                if self.events:

                    self.events.publish(
                        "StageCompleted",
                        stage_name
                    )

            except Exception as ex:

                state.fail_stage(
                    stage_name,
                    str(ex)
                )

                if self.events:

                    self.events.publish(
                        "StageFailed",
                        stage_name
                    )

                return ExecutionResult.failure_result(

                    execution_id=state.execution_id,

                    operation=state.operation,

                    errors=state.errors
                )

        state.status = "COMPLETED"

        return ExecutionResult.success_result(

            execution_id=state.execution_id,

            operation=state.operation,

            output=state.artifacts
        )
