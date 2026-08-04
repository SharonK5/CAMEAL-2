"""
Data lineage and provenance ontology.
"""

from enum import Enum


class ProvenanceType(str, Enum):

    ORIGINAL = "original"

    DERIVED = "derived"

    TRANSFORMED = "transformed"

    GENERATED = "generated"

    IMPORTED = "imported"



class ProvenanceSource(str, Enum):

    HUMAN = "human"

    SYSTEM = "system"

    SENSOR = "sensor"

    DOCUMENT = "document"

    MODEL = "model"

    EXTERNAL_API = "external_api"



class LineageEvent(str, Enum):

    CREATED = "created"

    INGESTED = "ingested"

    MODIFIED = "modified"

    VALIDATED = "validated"

    EXPORTED = "exported"

    ARCHIVED = "archived"
