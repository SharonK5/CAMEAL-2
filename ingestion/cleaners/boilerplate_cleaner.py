import re

from .base import Cleaner, CleaningResult


class BoilerplateCleaner(Cleaner):

    name = "boilerplate_removal"


    def __init__(
        self,
        patterns=None,
    ):

        self.patterns = patterns or []


    def clean(
        self,
        text,
        context,
    ):

        for pattern in self.patterns:

            text = re.sub(
                pattern,
                "",
                text,
                flags=re.IGNORECASE,
            )


        return CleaningResult(
            text,
            [
                "boilerplate_removed"
            ],
        )
