# operations/operation_metadata.py

from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass(frozen=True)
class OperationMetadata:
    """
    Descriptive metadata for an operation.

    This is not execution logic.
    """

    name: str

    version: str

    description: str


    # Ownership
    owner: Optional[str] = None

    domain: Optional[str] = None


    # Classification
    category: Optional[str] = None

    tags: List[str] = field(
        default_factory=list
    )


    # Lifecycle
    stability: str = "stable"

    deprecated: bool = False


    # Execution characteristics
    execution_mode: str = "sequential"

    estimated_cost: Optional[str] = None


    # Governance metadata
    risk_level: str = "LOW"

    requires_approval: bool = False

    requires_human_review: bool = False


    # Input/output contracts
    input_type: Optional[str] = None

    output_type: Optional[str] = None


    # Additional attributes
    attributes: Dict = field(
        default_factory=dict
    )
