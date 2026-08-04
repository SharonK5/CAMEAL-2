from abc import ABC, abstractmethod


class MemoryStore(ABC):


    @abstractmethod
    def write(
        self,
        key,
        value
    ):
        pass


    @abstractmethod
    def read(
        self,
        key
    ):
        pass


    @abstractmethod
    def delete(
        self,
        key
    ):
        pass
