# ingestion/stages/provenance_capture.py

from datetime import datetime, timezone
import uuid

from ingestion.stages.base_stage import BaseStage
from ingestion.context.execution_context import ExecutionContext
from ingestion.models import Provenance


class ProvenanceCaptureStage(BaseStage):
    name = "provenance_capture"

    def execute(
        self,
        context: ExecutionContext,
    ) -> ExecutionContext:
        # Get policy service
        policy = context.get_service("policy")
        
        if policy is None:
            # If no policy service, default to capturing
            capture = True
        else:
            policy_data = policy.get_policy_data("provenance")
            capture = policy_data.get("capture", True)

        if not capture:
            context.add_stage_output(
                self.name,
                {"status": "skipped", "reason": "policy_disabled"}
            )
            return context

        prov = Provenance(
            id=str(uuid.uuid4()),
            artifact_id=context.artifact.id if context.artifact else "",
            source_uri=context.request.source_uri,
            ingestion_pipeline=context.request.ingestion_type,
            stages_executed=list(context.stage_outputs.keys()),
            start_time=datetime.now(timezone.utc),
            end_time=datetime.now(timezone.utc)
        )
        context.provenance = prov

        context.add_stage_output(
            self.name,
            {
                "provenance_id": prov.id,
                "status": "captured",
                "stages_count": len(context.stage_outputs)
            }
        )

        # Record metrics
        context.record_stage_metric(
            self.name,
            "stages_captured",
            len(context.stage_outputs)
        )

        return context
