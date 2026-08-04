import re

from .base import Cleaner, CleaningResult


class WhitespaceCleaner(Cleaner):

    name = "whitespace_normalization"


    def clean(
        self,
        text,
        context,
    ):

        cleaned = re.sub(
            r"\s+",
            " ",
            text,
        ).strip()


        return CleaningResult(
            cleaned,
            [
                "whitespace_normalized"
            ],
        )
