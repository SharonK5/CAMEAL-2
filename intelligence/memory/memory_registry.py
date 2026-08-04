class MemoryRegistry:

    def __init__(self):
        self._registry = {}


    def register(
        self,
        name,
        memory_class
    ):
        self._registry[name] = memory_class


    def get(self, name):

        return self._registry.get(name)


    def available(self):

        return list(self._registry.keys())
