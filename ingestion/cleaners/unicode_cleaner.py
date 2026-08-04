import unicodedata

from .base import Cleaner, CleaningResult


class UnicodeCleaner(Cleaner):

    name = "unicode_normalization"


    def clean(
        self,
        text,
        context,
    ):

        normalized = unicodedata.normalize(
            "NFKC",
            text,
        )


        return CleaningResult(
            normalized,
            [
                "unicode_normalized"
            ],
        )
