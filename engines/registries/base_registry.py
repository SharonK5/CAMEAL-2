from abc import ABC, abstractmethod


class BaseRegistry(ABC):
    """
    Base registry contract.
    """

    def __init__(self):
        self._items = {}

    def register(self, name: str, item):
        if name in self._items:
            raise ValueError(
                f"{name} already registered"
            )

        self._items[name] = item


    def resolve(self, name: str):

        if name not in self._items:
            raise KeyError(
                f"{name} not found"
            )

        return self._items[name]


    def exists(self, name: str):

        return name in self._items


    def list(self):

        return list(self._items.keys())
