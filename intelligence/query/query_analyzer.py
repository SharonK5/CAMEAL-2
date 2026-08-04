"""
Query decomposition engine.
"""


from .query_parser import QueryParser
from .query_normalizer import QueryNormalizer


class QueryAnalyzer:


    def __init__(
        self,
        parser=None,
        normalizer=None,
    ):

        self.parser = (
            parser
            or QueryParser()
        )

        self.normalizer = (
            normalizer
            or QueryNormalizer()
        )


    def analyze(
        self,
        query: str
    ) -> dict:


        normalized = (
            self.normalizer.normalize(
                query
            )
        )


        structure = (
            self.parser.parse(
                normalized
            )
        )


        return {
            "normalized": normalized,
            "structure": structure,
        }
