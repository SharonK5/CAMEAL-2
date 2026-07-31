"""
PostgreSQL adapter – stub.
"""

from typing import Optional, List, Dict, Any
from context.manager.context_snapshot import ContextSnapshot
from ..context_repository import ContextRepository


class PostgreSQLRepository(ContextRepository):
    def __init__(self, host: str, port: int, database: str, username: str, password: str = ""):
        self.host = host
        self.port = port
        self.database = database
        self.username = username
        self.password = password
        # Not implemented yet
        raise NotImplementedError("PostgreSQL adapter not implemented yet")

    # All abstract methods would go here (stubbed)
