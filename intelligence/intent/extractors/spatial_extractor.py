"""
Spatial context extraction.
"""

from dataclasses import dataclass


@dataclass
class SpatialContext:

    location: str | None = None
    level: str | None = None



class SpatialExtractor:


    def __init__(
        self,
        gazetteer=None,
    ):

        self.gazetteer = gazetteer



    def extract(
        self,
        text: str,
    ):

        if self.gazetteer:

            return self.gazetteer.resolve(
                text
            )


        return SpatialContext()
