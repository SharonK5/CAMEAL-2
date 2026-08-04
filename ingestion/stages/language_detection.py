from __future__ import annotations

from .base_stage import BaseStage


class LanguageDetectionStage(BaseStage):

    name = "language_detection"

    dependencies = ("parsing",)

    def execute(self, context):

        text = context.document.text

        # Placeholder
        language = "en"

        context.metadata["language"] = language

        return context
