"""
Query normalization.
"""


class QueryNormalizer:


    def normalize(
        self,
        query: str
    ) -> str:

        query = query.strip()

        query = " ".join(
            query.lower().split()
        )

        return query
