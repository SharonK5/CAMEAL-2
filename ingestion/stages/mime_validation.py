from __future__ import annotations

from pathlib import Path

from .base_stage import BaseStage


class MimeValidationStage(BaseStage):

    name = "mime_validation"

    def execute(self, context):

        path = Path(context.request.source_uri.replace("file://", ""))

        context.add_stage_output(
            self.name,
            {
                "mime": path.suffix.lower(),
            },
        )

        return context
