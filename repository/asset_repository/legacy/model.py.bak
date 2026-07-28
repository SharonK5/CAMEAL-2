# repository/providers/model.py
from abc import ABC, abstractmethod
from typing import Any, Dict, Optional


class ModelProvider(ABC):
    """Abstract base for ML model backends."""

    @abstractmethod
    def load(self, model_path: str, **kwargs) -> Any:
        """Load a model from a path."""
        pass

    @abstractmethod
    def predict(self, inputs: Any, **kwargs) -> Any:
        """Run inference on the model."""
        pass

    @abstractmethod
    def metadata(self) -> Dict[str, Any]:
        """Return model metadata."""
        pass
