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


class InvalidContextTransition(Exception):
    """Raised when an invalid lifecycle transition is attempted."""


def can_transition(
    current: ContextStage,
    target: ContextStage,
) -> bool:
    """
    Check whether a context can move from one lifecycle
    stage to another.
    """
    return target in VALID_TRANSITIONS.get(current, [])


def validate_transition(
    current: ContextStage,
    target: ContextStage,
) -> None:
    """
    Raise InvalidContextTransition if the transition is not allowed.
    """
    if not can_transition(current, target):
        raise InvalidContextTransition(
            f"Cannot transition context from {current.value} to {target.value}"
        )


def is_terminal(stage: ContextStage) -> bool:
    """
    Check if a lifecycle stage is terminal (no further transitions allowed).
    """
    return len(VALID_TRANSITIONS.get(stage, [])) == 0
