"""
Foundation — Metadata Model
Metadata schema definition.
"""
from dataclasses import dataclass, field
from typing import List, Optional, Any
from uuid import UUID, uuid4

@dataclass
class FieldDefinition:
    """Definition of a metadata field."""
    name: str
    type: str  # e.g., "string", "integer", "boolean", "uuid", "timestamp"
    required: bool = False
    default: Optional[Any] = None
    description: str = ""

@dataclass
class MetadataModel:
    """Metadata schema definition."""
    schema_id: UUID = field(default_factory=uuid4)
    version: str = "1.0"
    name: str = ""
    fields: List[FieldDefinition] = field(default_factory=list)

    def validate(self, data: dict) -> bool:
        """Validate data against the schema."""
        for field in self.fields:
            if field.required and field.name not in data:
                return False
            if field.name in data:
                value = data[field.name]
                # Type checking (simplified)
                if field.type == "string" and not isinstance(value, str):
                    return False
                elif field.type == "integer" and not isinstance(value, int):
                    return False
                elif field.type == "boolean" and not isinstance(value, bool):
                    return False
        return True
