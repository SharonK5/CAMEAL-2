from __future__ import annotations

from .base_stage import BaseStage


class DuplicateDetectionStage(BaseStage):
    """
    Detect duplicate documents.
    """

    name = "duplicate_detection"

    def execute(self, context):

        context.add_stage_output(
            self.name,
            {
                "is_duplicate": False,
                "duplicate_of": None,
                "confidence": 0.0,
            },
        )

        return context
