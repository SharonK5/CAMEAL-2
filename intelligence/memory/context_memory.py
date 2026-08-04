from .base import BaseMemory


class ContextMemory(BaseMemory):

    def __init__(self):

        self.contexts = {}


    def store_context(
        self,
        context_id,
        context_object
    ):

        self.contexts[context_id] = {
            "context": context_object
        }


    def retrieve_context(
        self,
        context_id
    ):

        return self.contexts.get(
            context_id
        )


    def remove_context(
        self,
        context_id
    ):

        if context_id in self.contexts:
            del self.contexts[context_id]
