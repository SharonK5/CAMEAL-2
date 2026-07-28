"""
Foundation — Tenant Policy
Tenant-specific access rules.
"""
from dataclasses import dataclass
from enum import Enum

class IsolationLevel(str, Enum):
    STRICT = "strict"
    SHARED = "shared"
    HYBRID = "hybrid"

class DataClassification(str, Enum):
    PUBLIC = "public"
    INTERNAL = "internal"
    CONFIDENTIAL = "confidential"
    RESTRICTED = "restricted"

@dataclass
class TenantPolicy:
    """Tenant-specific access rules."""
    isolation_level: IsolationLevel = IsolationLevel.STRICT
    data_classification: DataClassification = DataClassification.INTERNAL

    def allows_access(self, classification: DataClassification) -> bool:
        """Check if the policy allows access to a given data classification."""
        # Simplified: production would have matrix logic
        allowed_order = {
            DataClassification.PUBLIC: [DataClassification.PUBLIC],
            DataClassification.INTERNAL: [DataClassification.PUBLIC, DataClassification.INTERNAL],
            DataClassification.CONFIDENTIAL: [DataClassification.PUBLIC, DataClassification.INTERNAL, DataClassification.CONFIDENTIAL],
            DataClassification.RESTRICTED: [DataClassification.PUBLIC, DataClassification.INTERNAL, DataClassification.CONFIDENTIAL, DataClassification.RESTRICTED],
        }
        return classification in allowed_order.get(self.data_classification, [])
