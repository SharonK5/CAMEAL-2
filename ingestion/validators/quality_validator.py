# ingestion/validators/quality_validator.py
class QualityValidator:
    def validate(self, document) -> bool:
        return bool(document.content)
