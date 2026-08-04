"""
Query embedding interface.
"""


class QueryEmbedder:


    def __init__(
        self,
        model=None,
    ):

        self.model = model


    def embed(
        self,
        query: str
    ):

        if not self.model:

            raise RuntimeError(
                "Embedding model unavailable"
            )


        return self.model.encode(
            query
        )
