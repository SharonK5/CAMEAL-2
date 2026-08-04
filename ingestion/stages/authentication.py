# ingestion/stages/authentication.py
from ingestion.stages.base_stage import BaseStage
from ingestion.contracts import ExecutionContext

class AuthenticationStage(BaseStage):
    def get_name(self) -> str:
        return "authentication"

    def execute(self, context: ExecutionContext) -> ExecutionContext:
        # Stub – could check credentials from request options
        return context
