# repository/intelligence_memory/model_repository/validators.py
from ...foundation.exceptions import ValidationError


class ModelValidator:
    @staticmethod
    def validate_model(model: "MLModel") -> None:
        if not model.name:
            raise ValidationError("Model name is required")
        if not model.description:
            raise ValidationError("Model description is required")
        if not model.domain:
            raise ValidationError("Domain is required")
        if not model.model_type:
            raise ValidationError("Model type is required")

    @staticmethod
    def validate_prompt(prompt: "Prompt") -> None:
        if not prompt.name:
            raise ValidationError("Prompt name is required")
        if not prompt.template:
            raise ValidationError("Template is required")

    @staticmethod
    def validate_embedding_model(emb: "EmbeddingModel") -> None:
        if not emb.name:
            raise ValidationError("Embedding model name is required")
        if emb.dimension <= 0:
            raise ValidationError("Dimension must be positive")

    @staticmethod
    def validate_evaluation(eval: "ModelEvaluation") -> None:
        if not eval.model_id:
            raise ValidationError("Model ID is required")
        if not eval.model_version:
            raise ValidationError("Model version is required")
