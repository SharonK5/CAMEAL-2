"""
CAMEAL Context Lifecycle Stages

Defines the controlled lifecycle states of a context object.
"""

from enum import Enum


class ContextStage(str, Enum):
    """
    Lifecycle states of a CAMEAL context object.

    RAW:
        Original evidence before context extraction.

    EXTRACTED:
        Context explicitly extracted from source material.

    ENRICHED:
        Context augmented through ontology, registry,
        normalization, and inference.

    VALIDATED:
        Context passed validation checks and is ready
        for downstream reasoning, persistence, or reporting.
    """

    RAW = "raw"
    EXTRACTED = "extracted"
    ENRICHED = "enriched"
    VALIDATED = "validated"


# Allowed lifecycle transitions
VALID_TRANSITIONS = {
    ContextStage.RAW: [
        ContextStage.EXTRACTED,
    ],
    ContextStage.EXTRACTED: [
        ContextStage.ENRICHED,
    ],
    ContextStage.ENRICHED: [
        ContextStage.VALIDATED,
    ],
    ContextStage.VALIDATED: [],
}


def can_transition(
    current: ContextStage,
    target: ContextStage,
) -> bool:
    """
    Check whether a context can move from one lifecycle
    stage to another.
    """
    return target in VALID_TRANSITIONS.get(current, [])
