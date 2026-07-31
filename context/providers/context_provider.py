from abc import ABC, abstractmethod
from typing import Sequence
from context.governance import GovernanceContext

class ContextProvider(ABC):
    @abstractmethod
    def get(self, identifier: str) -> GovernanceContext | None:
        pass

    @abstractmethod
    def list_identifiers(self) -> Sequence[str]:
        pass

    @abstractmethod
    def load_all(self) -> Sequence[GovernanceContext]:
        pass
