class MemoryPolicy:


    def __init__(
        self,
        config
    ):
        self.config = config


    def retention_period(
        self,
        memory_type
    ):

        return self.config.get(
            memory_type,
            {}
        ).get(
            "retention"
        )


    def allow_storage(
        self,
        memory_type
    ):

        return self.config.get(
            memory_type,
            {}
        ).get(
            "enabled",
            True
        )
