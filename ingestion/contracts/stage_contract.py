# ingestion/contracts/stage_contract.py

from abc import ABC, abstractmethod
from typing import Any, Dict


class Stage(ABC):
    """
    Legacy stage interface.
    
    This is maintained for backward compatibility.
    New stages should inherit from BaseStage instead.
    """
    
    @abstractmethod
    def process(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process the context (in-place modification) and return updated context.
        
        Legacy interface. Use BaseStage.execute() instead.
        """
        pass
    
    @abstractmethod
    def get_name(self) -> str:
        """Get the name of the stage."""
        pass
