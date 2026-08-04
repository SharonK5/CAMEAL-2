"""
Temporal context extraction.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class TemporalContext:

    start: Optional[str] = None
    end: Optional[str] = None
    reference: Optional[str] = None



class TemporalExtractor:


    def extract(
        self,
        text: str,
    ) -> TemporalContext:

        return TemporalContext(

            reference=self._detect_reference(
                text
            )
        )


    def _detect_reference(
        self,
        text,
    ):

        keywords = {

            "current": "current",
            "historical": "past",
            "future": "projection"

        }


        for key,value in keywords.items():

            if key in text.lower():
                return value


        return None
