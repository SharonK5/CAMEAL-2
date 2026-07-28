# repository/data_memory/raw_repository/validators.py
from ...foundation.exceptions import ValidationError


class RawValidator:
    """
    Generic validator for raw data ingestion.

    Can be extended by sector‑specific validators.
    """

    def validate_document(self, data: bytes, filename: str, file_format) -> None:
        """Validate a raw document."""
        if not data:
            raise ValidationError("Document data is empty")
        if not filename:
            raise ValidationError("Filename is required")
        if len(data) > 1024 * 1024 * 1024:  # 1GB limit
            raise ValidationError("Document exceeds maximum size (1GB)")

    def validate_dataset(self, data: bytes, name: str, file_format) -> None:
        """Validate a raw dataset."""
        if not data:
            raise ValidationError("Dataset data is empty")
        if not name:
            raise ValidationError("Dataset name is required")
