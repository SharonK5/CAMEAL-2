from abc import ABC, abstractmethod
from datetime import datetime
from uuid import uuid4


class BaseMemory(ABC):

    def __init__(
        self,
        content,
        owner=None,
        metadata=None
    ):
        self.memory_id = str(uuid4())
        self.content = content
        self.owner = owner
        self.metadata = metadata or {}
        self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()


    @abstractmethod
    def store(self):
        pass


    @abstractmethod
    def retrieve(self, query):
        pass


    @abstractmethod
    def delete(self):
        pass
