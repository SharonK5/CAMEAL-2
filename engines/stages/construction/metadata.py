"""
Metadata Construction Stage

Creates immutable metadata for the constructed context object.

Responsibilities:
- Generate context identity
- Attach version information
- Record execution metadata
- Capture creation timestamps
- Link pipeline execution lineage

Does NOT:
- Define policies
- Validate governance rules
- Store metadata
"""


from datetime import datetime, timezone

from ..base_stage import BaseStage
from ..stage_result import StageResult


class MetadataStage(BaseStage):
    """
    Builds metadata artifact for GovernanceContext.
    """

    name = "metadata"
    version = "1.0.0"


    def execute(self, context):
        """
        Generate context metadata.
        """

        metadata_builder = (
            context.services
            .metadata_builder
        )


        metadata = metadata_builder.build(
            context={
                "execution_id": context.execution_id,
                "operation": context.operation,
                "artifacts": context.artifacts,
                "timestamp": datetime.now(
                    timezone.utc
                ),
            }
        )


        return StageResult(

            success=True,

            output=metadata,

            artifacts={
                "metadata": metadata
            }
        )
