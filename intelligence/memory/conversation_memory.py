from .base import BaseMemory


class ConversationMemory(BaseMemory):

    def __init__(self):
        self.messages = []


    def add_message(
        self,
        role,
        content,
        metadata=None
    ):

        self.messages.append(
            {
                "role": role,
                "content": content,
                "metadata": metadata or {}
            }
        )


    def get_history(self, limit=None):

        if limit:
            return self.messages[-limit:]

        return self.messages


    def clear(self):

        self.messages = []
