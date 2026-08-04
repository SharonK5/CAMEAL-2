from ingestion.stages.base_stage import BaseStage
from ingestion.contracts import ExecutionContext


class OCRStage(BaseStage):

    def get_name(self) -> str:
        return "ocr"


    def execute(
        self,
        context: ExecutionContext,
    ) -> ExecutionContext:

        policy_registry = context.get_service(
            "policy"
        )

        policy = policy_registry.get_policy_data(
            "ocr"
        )

        if not policy.get(
            "enabled",
            False,
        ):
            return context


        # OCR implementation here

        return context
