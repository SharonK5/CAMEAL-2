from abc import ABC, abstractmethod


class TrustContract(ABC):


    @abstractmethod
    def evaluate(
        self,
        entity_id: str
    ) -> float:
        """
        Return trust score.
        """
        pass


    @abstractmethod
    def verify_certificate(
        self,
        certificate: str
    ) -> bool:
        pass
