from abc import ABC, abstractmethod


class BaseStage(ABC):
    """
    Universal execution contract.
    """

    name: str = None
    version: str = "1.0.0"


    @abstractmethod
    def execute(self, context):
        """
        Execute stage logic.

        Returns:
            StageResult
        """
        pass


    def validate(self, context):
        """
        Optional pre-execution validation.
        """
        return True


    def metadata(self):

        return {
            "name": self.name,
            "version": self.version
        }
