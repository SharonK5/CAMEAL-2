from bs4 import BeautifulSoup

from .base import Cleaner, CleaningResult


class HTMLCleaner(Cleaner):

    name = "html_cleaning"


    def clean(
        self,
        text,
        context,
    ):

        soup = BeautifulSoup(
            text,
            "html.parser",
        )


        cleaned = soup.get_text(
            separator=" "
        )


        return CleaningResult(
            cleaned,
            [
                "html_removed"
            ],
        )
