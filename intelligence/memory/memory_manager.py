class MemoryManager:


    def __init__(
        self,
        registry,
        store,
        policy
    ):

        self.registry = registry
        self.store = store
        self.policy = policy


    def create(
        self,
        memory_type
    ):

        memory_class = self.registry.get(
            memory_type
        )

        if not memory_class:
            raise ValueError(
                f"Unknown memory type: {memory_type}"
            )

        return memory_class(
            self.store,
            self.policy
        )
