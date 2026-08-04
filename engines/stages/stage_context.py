class StageContext:
    """
    Runtime context available to stages.
    """

    def __init__(
        self,
        execution_context
    ):

        self.execution_context = execution_context

        self.input = (
            execution_context.payload
        )

        self.artifacts = {}

        self.logs = []

        self.metadata = {}


    def add_artifact(
        self,
        key,
        value
    ):

        self.artifacts[key] = value


    def add_log(
        self,
        message
    ):

        self.logs.append(message)
