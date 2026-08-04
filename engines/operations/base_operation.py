from abc import ABC, abstractmethod


class BaseOperation(ABC):
    """
    Defines a workflow operation.

    Operations describe WHAT should happen.
    The DynamicExecutionEngine decides HOW it runs.
    """

    name: str = None
    version: str = "1.0.0"


    @abstractmethod
    def build_pipeline(self):
        """
        Returns ordered pipeline stages.
        """
        pass


    def validate_input(self, payload):
        """
        Optional input validation hook.
        """
        return True


    def metadata(self):
        return {
            "name": self.name,
            "version": self.version
        }
