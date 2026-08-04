"""
Query parser.

Transforms raw input into structured representation.
"""


class QueryParser:


    def parse(
        self,
        query: str
    ) -> dict:

        return {
            "raw": query,
            "tokens": query.split(),
            "length": len(query),
        }
