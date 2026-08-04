from abc import ABC, abstractmethod


class PolicyContract(ABC):


    @abstractmethod
    def evaluate(
        self,
        subject: dict,
        action: str,
        resource: str
    ) -> bool:
        pass
