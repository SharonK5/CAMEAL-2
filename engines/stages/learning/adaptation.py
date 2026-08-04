class AdaptationStage(BaseStage):

    name = "learning.adaptation"


    def execute(self, context):

        approved_changes = (
            context.artifacts
            .get(
                "approved_changes"
            )
        )


        result = (
            context.services
            .adaptation_engine
            .apply(
                approved_changes
            )
        )


        return StageResult(
            success=True,
            output=result
        )
