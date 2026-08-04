# repository/foundation/sector.py
"""
Sector configuration for domain-specific adaptation.

Sectors provide custom:
    - Validators
    - Parsers
    - Metadata schemas
    - Ontologies
    - Indicators
    - Assessment rules
"""

from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional


@dataclass
class SectorConfig:
    """
    Configuration for a sector (agriculture, climate, health, etc.).

    All repositories accept an optional sector configuration to
    customise behaviour without changing core logic.
    """

    name: str
    description: Optional[str] = None

    # Metadata schema for validation (e.g., {"crop_type": {"type": "string", "required": True}})
    metadata_schema: Dict[str, Any] = field(default_factory=dict)

    # List of validator class paths (e.g., ["sector.agriculture.validators.AgricultureValidator"])
    validators: List[str] = field(default_factory=list)

    # File format to parser class mapping (e.g., {"csv": "sector.agriculture.parsers.CropDataParser"})
    parsers: Dict[str, str] = field(default_factory=dict)

    # Default tags applied to all ingested objects
    default_tags: List[str] = field(default_factory=list)

    # Class path to ontology manager (e.g., "sector.agriculture.ontology.AgricultureOntology")
    ontology: Optional[str] = None

    # List of domain indicators (e.g., ["yield_per_hectare", "rainfall_anomaly"])
    indicators: List[str] = field(default_factory=list)

    # List of assessment rule class paths
    assessment_rules: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        """Serialise configuration."""
        return {
            "name": self.name,
            "description": self.description,
            "metadata_schema": self.metadata_schema,
            "validators": self.validators,
            "parsers": self.parsers,
            "default_tags": self.default_tags,
            "ontology": self.ontology,
            "indicators": self.indicators,
            "assessment_rules": self.assessment_rules,
        }
