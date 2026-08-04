from collections import Counter

from .base import Cleaner, CleaningResult


class HeaderFooterCleaner(Cleaner):

    name = "header_footer_removal"


    def clean(
        self,
        text,
        context,
    ):

        pages = text.split(
            "\f"
        )


        if len(pages) < 3:
            return CleaningResult(
                text
            )


        first_lines = []

        last_lines = []


        for page in pages:

            lines = page.splitlines()

            if lines:
                first_lines.append(
                    lines[0]
                )

                last_lines.append(
                    lines[-1]
                )


        headers = {
            item
            for item, count
            in Counter(first_lines).items()
            if count > len(pages) * 0.5
        }


        footers = {
            item
            for item, count
            in Counter(last_lines).items()
            if count > len(pages) * 0.5
        }


        cleaned_pages = []


        for page in pages:

            lines = [
                line
                for line in page.splitlines()
                if line not in headers
                and line not in footers
            ]

            cleaned_pages.append(
                "\n".join(lines)
            )


        return CleaningResult(
            "\f".join(cleaned_pages),
            [
                "headers_removed",
                "footers_removed",
            ],
        )
