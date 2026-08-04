# repository/intelligence_memory/model_repository/repository.py
import uuid
import logging
from typing import Dict, Any, List, Optional

from ...foundation.base import Repository
from ...foundation.exceptions import EntityNotFoundError, DuplicateEntityError
from ...foundation.events import RepositoryEvent

from .models import MLModel, Prompt, EmbeddingModel, ModelEvaluation, ModelVersion
from .validators import ModelValidator

from kernel.events import EventBus
from kernel.lifecycle import HealthStatus

logger = logging.getLogger(__name__)


class ModelRepository(Repository):
    """Repository for ML models, prompts, embedding models, and evaluations."""

    def __init__(self, event_bus: Optional[EventBus] = None, sector=None):
        super().__init__(event_bus=event_bus, sector=sector)
        self._models: Dict[str, MLModel] = {}
        self._prompts: Dict[str, Prompt] = {}
        self._embedding_models: Dict[str, EmbeddingModel] = {}
        self._evaluations: Dict[str, ModelEvaluation] = {}
        self._validator = ModelValidator()

    def start(self) -> None:
        self._initialized = True
        self._running = True
        logger.info("ModelRepository started")

    def stop(self) -> None:
        self._initialized = False
        self._running = False
        logger.info("ModelRepository stopped")

    def health(self) -> HealthStatus:
        return HealthStatus.HEALTHY if self._initialized else HealthStatus.UNHEALTHY

    # ---------- Models ----------
    def store_model(self, model: MLModel) -> str:
        self._validator.validate_model(model)
        if not model.id:
            model.id = str(uuid.uuid4())
        if model.id in self._models:
            raise DuplicateEntityError(f"Model '{model.id}' already exists")
        self._models[model.id] = model
        return model.id

    def get_model(self, model_id: str) -> Optional[MLModel]:
        return self._models.get(model_id)

    def update_model(self, model_id: str, changes: Dict[str, Any]) -> str:
        model = self._models.get(model_id)
        if not model:
            raise EntityNotFoundError(f"Model '{model_id}' not found")
        for key, value in changes.items():
            if hasattr(model, key):
                setattr(model, key, value)
        model.touch()
        return model_id

    def add_model_version(self, model_id: str, version: ModelVersion) -> str:
        model = self._models.get(model_id)
        if not model:
            raise EntityNotFoundError(f"Model '{model_id}' not found")
        # Check if version already exists
        for v in model.versions:
            if v.version == version.version:
                raise DuplicateEntityError(f"Version '{version.version}' already exists for model '{model_id}'")
        if not version.id:
            version.id = str(uuid.uuid4())
        model.versions.append(version)
        model.touch()
        # Update current version if not set
        if not model.current_version:
            model.current_version = version.version
        return version.id

    def get_model_versions(self, model_id: str) -> List[ModelVersion]:
        model = self._models.get(model_id)
        return model.versions if model else []

    # ---------- Prompts ----------
    def store_prompt(self, prompt: Prompt) -> str:
        self._validator.validate_prompt(prompt)
        if not prompt.id:
            prompt.id = str(uuid.uuid4())
        if prompt.id in self._prompts:
            raise DuplicateEntityError(f"Prompt '{prompt.id}' already exists")
        self._prompts[prompt.id] = prompt
        return prompt.id

    def get_prompt(self, prompt_id: str) -> Optional[Prompt]:
        return self._prompts.get(prompt_id)

    def get_prompt_by_name(self, name: str) -> Optional[Prompt]:
        for p in self._prompts.values():
            if p.name == name:
                return p
        return None

    # ---------- Embedding Models ----------
    def store_embedding_model(self, emb: EmbeddingModel) -> str:
        self._validator.validate_embedding_model(emb)
        if not emb.id:
            emb.id = str(uuid.uuid4())
        if emb.id in self._embedding_models:
            raise DuplicateEntityError(f"Embedding model '{emb.id}' already exists")
        self._embedding_models[emb.id] = emb
        return emb.id

    def get_embedding_model(self, emb_id: str) -> Optional[EmbeddingModel]:
        return self._embedding_models.get(emb_id)

    # ---------- Evaluations ----------
    def store_evaluation(self, eval: ModelEvaluation) -> str:
        self._validator.validate_evaluation(eval)
        # Ensure model exists
        if eval.model_id not in self._models:
            raise EntityNotFoundError(f"Model '{eval.model_id}' not found")
        if not eval.id:
            eval.id = str(uuid.uuid4())
        if eval.id in self._evaluations:
            raise DuplicateEntityError(f"Evaluation '{eval.id}' already exists")
        self._evaluations[eval.id] = eval
        return eval.id

    def get_evaluation(self, eval_id: str) -> Optional[ModelEvaluation]:
        return self._evaluations.get(eval_id)

    def get_evaluations_for_model(self, model_id: str) -> List[ModelEvaluation]:
        return [e for e in self._evaluations.values() if e.model_id == model_id]

    # ---------- Base Repository ----------
    def get(self, entity_id: str) -> Optional[Dict[str, Any]]:
        if entity_id in self._models:
            return self._models[entity_id].to_dict()
        if entity_id in self._prompts:
            return self._prompts[entity_id].to_dict()
        if entity_id in self._embedding_models:
            return self._embedding_models[entity_id].to_dict()
        if entity_id in self._evaluations:
            return self._evaluations[entity_id].to_dict()
        return None

    def store(self, obj: Dict[str, Any]) -> str:
        obj_type = obj.get("type")
        if obj_type == "model":
            return self.store_model(MLModel(**obj))
        elif obj_type == "prompt":
            return self.store_prompt(Prompt(**obj))
        elif obj_type == "embedding_model":
            return self.store_embedding_model(EmbeddingModel(**obj))
        elif obj_type == "evaluation":
            return self.store_evaluation(ModelEvaluation(**obj))
        else:
            raise ValueError(f"Unknown model type: {obj_type}")

    def update(self, entity_id: str, changes: Dict[str, Any]) -> str:
        if entity_id in self._models:
            return self.update_model(entity_id, changes)
        elif entity_id in self._prompts:
            prompt = self._prompts[entity_id]
            for key, value in changes.items():
                if hasattr(prompt, key):
                    setattr(prompt, key, value)
            prompt.touch()
            return entity_id
        else:
            raise EntityNotFoundError(f"Entity '{entity_id}' not found")

    def search(self, query: Dict[str, Any]) -> List[Dict[str, Any]]:
        domain = query.get("domain")
        results = []
        for model in self._models.values():
            if domain and model.domain != domain:
                continue
            results.append(model.to_dict())
        return results

    def delete(self, entity_id: str) -> bool:
        if entity_id in self._models:
            del self._models[entity_id]
            return True
        if entity_id in self._prompts:
            del self._prompts[entity_id]
            return True
        if entity_id in self._embedding_models:
            del self._embedding_models[entity_id]
            return True
        if entity_id in self._evaluations:
            del self._evaluations[entity_id]
            return True
        return False
