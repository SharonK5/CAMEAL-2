from abc import ABC, abstractmethod
from datetime import datetime


class AuditContract(ABC):


    @abstractmethod
    def record_event(
        self,
        event_type: str,
        actor: str,
        details: dict
    ):
        """
        Store immutable audit evidence.
        """
        pass


    @abstractmethod
    def query_events(
        self,
        filters: dict
    ):
        pass
