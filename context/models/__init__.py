"""
CAMEAL Context Kernel - Core Data Models

Immutable contracts shared across:
- Evidence layer
- Context construction
- Inference
- Confidence assessment
- Governance decisions
- Lifecycle management

Models contain state and validation only.
They do not contain business rules or execution logic.
"""

from .context import GovernanceContext
from .evidence import Evidence
from .assessment import Assessment
from .confidence import ConfidenceResult
from .metadata import Metadata
from .provenance import Provenance
from .decision import Decision
from .lifecycle import LifecycleState

from .factory import ModelFactory
from .builders import ContextBuilder
from .serializers import ModelSerializer


__all__ = [
    # Core contracts
    "GovernanceContext",
    "Evidence",
    "Assessment",
    "ConfidenceResult",
    "Metadata",
    "Provenance",
    "Decision",
    "LifecycleState",

    # Controlled construction
    "ModelFactory",
    "ContextBuilder",

    # Serialization boundary
    "ModelSerializer",
]
