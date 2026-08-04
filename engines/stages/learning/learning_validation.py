class LearningValidationStage(BaseStage):

    name = "learning.validation"


    def execute(self, context):

        result = (
            context.services
            .evaluation_engine
            .compare(
                before=context.artifacts["baseline"],
                after=context.artifacts["adapted"]
            )
        )


        return StageResult(
            success=True,
            output=result
        )
