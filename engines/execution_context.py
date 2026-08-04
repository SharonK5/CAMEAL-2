from uuid import uuid4
from datetime import datetime


class ExecutionContext:

    def __init__(
        self,
        operation,
        payload,
        metadata=None
    ):

        self.id = str(uuid4())

        self.operation = operation

        self.payload = payload

        self.metadata = metadata or {}

        self.artifacts = {}

        self.state = "CREATED"

        self.errors = []

        self.started_at = datetime.utcnow()


    def add_artifact(
        self,
        key,
        value
    ):

        self.artifacts[key] = value
