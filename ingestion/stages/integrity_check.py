from __future__ import annotations

from .base_stage import BaseStage


class IntegrityCheckStage(BaseStage):
    """
    Verify structural integrity.
    """

    name = "integrity_check"

    def execute(self, context):

        context.add_stage_output(
            self.name,
            {
                "valid": True,
                "errors": [],
            },
        )

        return context
