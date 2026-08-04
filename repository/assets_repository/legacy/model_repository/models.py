# repository/intelligence_memory/model_repository/models.py
from dataclasses import dataclass, field
from typing import Optional, Dict, Any, List

from ...foundation.models import BaseEntity


@dataclass
class ModelVersion(BaseEntity):
    """A version of an ML model."""
    model_id: str
    version: str
    artifact_path: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class MLModel(BaseEntity):
    """A machine learning model."""
    name: str
    description: str
    domain: str
    model_type: str  # e.g., "classification", "regression", "generative"
    framework: Optional[str] = None  # e.g., "pytorch", "tensorflow", "sklearn"
    current_version: str = "1.0.0"
    versions: List[ModelVersion] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class Prompt(BaseEntity):
    """A prompt template for LLM interactions."""
    name: str
    description: str
    template: str
    version: str = "1.0"
    domain: Optional[str] = None
    parameters: Dict[str, Any] = field(default_factory=dict)


@dataclass
class EmbeddingModel(BaseEntity):
    """An embedding model."""
    name: str
    dimension: int
    description: Optional[str] = None
    model_path: Optional[str] = None
    version: str = "1.0"


@dataclass
class ModelEvaluation(BaseEntity):
    """Evaluation results for a model.""" model_id: str model_version: str metrics: Dict[str, float] = 
    field(default_factory=dict) test_dataset: Optional[str] = None evaluation_date: Optional[str] = None 
    evaluator: Optional[str] = None
