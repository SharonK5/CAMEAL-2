"""
Indexing Stage.

Creates searchable representations.

Supports:
- keyword indexes
- vector indexes
- metadata indexes

Does NOT:
- own vector database
- perform embeddings directly
"""

from .base_stage import BaseStage


class IndexingStage(BaseStage):

    name = "indexing"


    def __init__(
        self,
        index_registry,
    ):

        self.index_registry = index_registry



    def execute(
        self,
        context,
    ):

        evidence_objects = (
            context.evidence_objects
        )


        indexed_items = []


        for evidence in evidence_objects:

            result = (
                self.index_registry
                .index(evidence)
            )

            indexed_items.append(
                result
            )


        context.metadata[
            "indexing"
        ] = {

            "indexed_count":
                len(indexed_items),

            "indexes":
                indexed_items
        }


        return context
