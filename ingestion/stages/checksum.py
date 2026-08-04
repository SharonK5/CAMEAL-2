from .base_stage import BaseStage


class ChecksumStage(BaseStage):

    name = "checksum"

    def execute(self, context):

        context.add_stage_output(
            self.name,
            {
                "status": "computed"
            }
        )

        return context
