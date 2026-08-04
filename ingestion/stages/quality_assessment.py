"""
Evidence quality assessment stage.
"""

from datetime import datetime, timezone

from ingestion.stages.base_stage import BaseStage
from ingestion.context.execution_context import ExecutionContext


class QualityAssessmentStage(BaseStage):

    name = "quality_assessment"

    def __init__(
        self,
        scorer=None
    ):

        self.scorer = scorer

    def execute(
        self,
        context: ExecutionContext,
    ) -> ExecutionContext:

        assessments = []

        documents = [context.document] if context.document else []

        for document in documents:

            score = self.assess(
                document
            )

            assessments.append(
                score
            )

        context.quality_scores = assessments

        # Store assessment results as stage output
        context.add_stage_output(
            self.name,
            {
                "action": "quality_assessed",
                "timestamp": datetime.now(timezone.utc),
                "scores": assessments,
                "document_count": len(documents)
            }
        )

        # Record metrics
        context.record_stage_metric(
            self.name,
            "document_count",
            len(documents)
        )
        
        if assessments:
            avg_quality = sum(s.get("quality", 0) for s in assessments) / len(assessments)
            context.record_stage_metric(
                self.name,
                "average_quality",
                avg_quality
            )

        return context

    def assess(
        self,
        document
    ):

        if self.scorer:

            return self.scorer.score(
                document
            )

        return {
            "document_id": document.id,
            "quality": 1.0,
            "checks": {
                "content_present": bool(
                    document.content
                ),
                "metadata_present": bool(
                    document.metadata
                )
            }
        }
