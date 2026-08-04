class KnowledgeUpdateStage(BaseStage):

    name = "learning.knowledge_update"


    def execute(self, context):

        proposal = (
            context.services
            .knowledge_engine
            .generate_update(
                context.artifacts
            )
        )

        return StageResult(
            success=True,
            output=proposal
        )
