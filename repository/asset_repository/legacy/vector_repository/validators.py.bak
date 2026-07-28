# repository/intelligence_memory/vector_repository/validators.py
from ...foundation.exceptions import ValidationError


class VectorValidator:
    @staticmethod
    def validate_index(index: "SemanticIndex") -> None:
        if not index.name:
            raise ValidationError("Index name is required")
        if not index.domain:
            raise ValidationError("Domain is required")
        if index.dimension <= 0:
            raise ValidationError("Dimension must be positive")

    @staticmethod
    def validate_embedding(embedding: "Embedding") -> None:
        if not embedding.index_id:
            raise ValidationError("Index ID is required")
        if not embedding.content:
            raise ValidationError("Content is required")
        if not embedding.embedding:
            raise ValidationError("Embedding vector is required")
