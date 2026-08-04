"""
Context ontology enumerations.
"""

from enum import Enum


class ContextDimension(str, Enum):

    SPATIAL = "spatial"

    TEMPORAL = "temporal"

    JURISDICTIONAL = "jurisdictional"

    INSTITUTIONAL = "institutional"

    OPERATIONAL = "operational"



class ContextState(str, Enum):

    DRAFT = "draft"

    VALIDATED = "validated"

    ACTIVE = "active"

    SUPERSEDED = "superseded"

    ARCHIVED = "archived"



class ContextSourceType(str, Enum):

    DOCUMENT = "document"

    DATASET = "dataset"

    SENSOR = "sensor"

    HUMAN_INPUT = "human_input"

    MODEL_OUTPUT = "model_output"
