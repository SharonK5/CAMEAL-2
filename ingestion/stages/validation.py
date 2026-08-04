# ingestion/stages/validation.py

from ingestion.stages.base_stage import BaseStage
from ingestion.contracts import ExecutionContext


class ValidationStage(BaseStage):

    def get_name(self) -> str:
        return "validation"


    def execute(
        self,
        context: ExecutionContext,
    ) -> ExecutionContext:

        policy_registry = context.get_service(
            "policy"
        )

        if policy_registry is None:
            raise RuntimeError(
                "Policy registry not available in execution context"
            )


        policy = policy_registry.get_policy_data(
            "quality"
        )


        # Validation logic will use policy configuration.
        #
        # Example:
        # validator_registry = context.get_service("validator")
        # validator = validator_registry.resolve(...)


        context.add_stage_output(
            "validation",
            {
                "policy": policy,
                "status": "completed",
            }
        )

        return context
