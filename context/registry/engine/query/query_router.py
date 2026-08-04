"""
query_router.py
"""


from .exact_query import ExactQuery
from .metadata_query import MetadataQuery
from .graph_query import GraphQuery
from .semantic_query import SemanticQuery


class QueryRouter:


    def __init__(
        self,
        index,
        vector_store=None,
        graph=None
    ):

        self.exact = ExactQuery(index)

        self.metadata = MetadataQuery(index)

        self.graph = GraphQuery(graph)

        self.semantic = SemanticQuery(
            vector_store
        )


    def route(self, query):

        # Explicit mode

        if query.mode == "exact":
            return self.exact.execute(query)


        if query.mode == "metadata":
            return self.metadata.execute(query)


        if query.mode == "graph":
            return self.graph.execute(query)


        if query.mode == "semantic":
            return self.semantic.execute(query)


        # Automatic routing

        if query.filters:
            return self.metadata.execute(query)


        if self.exact.exists(query):
            return self.exact.execute(query)


        return self.semantic.execute(query)
