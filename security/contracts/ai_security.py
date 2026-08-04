from abc import ABC, abstractmethod


class AISecurityContract(ABC):


    @abstractmethod
    def validate_model(
        self,
        model_id: str
    ) -> bool:
        pass


    @abstractmethod
    def assess_output(
        self,
        output: str,
        context: dict
    ):
        pass


    @abstractmethod
    def require_human_review(
        self,
        risk_score: float
    ) -> bool:
        pass
