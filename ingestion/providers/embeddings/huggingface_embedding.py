# ingestion/providers/embeddings/huggingface_embedding.py
class HuggingFaceEmbedding:
    def embed(self, text: str) -> list:
        return [0.1] * 384
