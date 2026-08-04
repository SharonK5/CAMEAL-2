"""
registry_query.py

Main query interface.
"""

from .query_router import QueryRouter


class RegistryQuery:

    def __init__(self, index, vector_store=None, graph=None):

        self.router = QueryRouter(
            index=index,
            vector_store=vector_store,
            graph=graph
        )


    def execute(self, query):

        return self.router.route(query)
