from __future__ import annotations

from .base_stage import BaseStage


class VirusScanStage(BaseStage):

    name = "virus_scan"

    def execute(self, context):

        context.add_stage_output(
            self.name,
            {
                "infected": False,
            },
        )

        return context
