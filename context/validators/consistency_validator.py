"""
CAMEAL Context Consistency Validator
"""

from typing import Dict, List, Any
from .base_validator import BaseValidator
from .validation_report import ValidationIssue, ValidationSeverity
from context.ontology.ontology_service import ContextOntologyService   # absolute import


class ConsistencyValidator(BaseValidator):
    name = "ConsistencyValidator"

    def __init__(self, ontology_service: ContextOntologyService):
        self.ontology = ontology_service

    def validate(self, context: Dict[str, Any]) -> List[ValidationIssue]:
        issues = []
        spatial = context.get("spatial")
        jurisdiction = context.get("jurisdictional")
        institutional = context.get("institutional")
        environmental = context.get("environmental")

        if spatial and jurisdiction:
            spatial_unit = spatial.get("location")
            jurisdiction_unit = jurisdiction.get("area")
            if spatial_unit and jurisdiction_unit:
                if not self.ontology.contains(jurisdiction_unit, spatial_unit):
                    issues.append(ValidationIssue(
                        validator=self.name,
                        field="jurisdictional.area",
                        message=f"Spatial location '{spatial_unit}' is not contained within jurisdiction '{jurisdiction_unit}'. Consider aligning.",
                        severity=ValidationSeverity.WARNING,
                        code="CS-010"
                    ))

        if institutional and spatial:
            operating_areas = institutional.get("operating_area")
            location = spatial.get("location")
            if operating_areas and location:
                contained = any(self.ontology.contains(area, location) for area in operating_areas)
                if not contained:
                    issues.append(ValidationIssue(
                        validator=self.name,
                        field="institutional.operating_area",
                        message=f"Institution operating areas do not contain location '{location}'. Check if this is intentional.",
                        severity=ValidationSeverity.WARNING,
                        code="CS-020"
                    ))

        if environmental and spatial:
            env_location = environmental.get("location")
            spatial_location = spatial.get("location")
            if env_location and spatial_location:
                env_in_spatial = self.ontology.contains(spatial_location, env_location)
                spatial_in_env = self.ontology.contains(env_location, spatial_location)
                if not (env_in_spatial or spatial_in_env):
                    issues.append(ValidationIssue(
                        validator=self.name,
                        field="environmental.location",
                        message=f"Environmental location '{env_location}' is not related to spatial location '{spatial_location}'. Check if this is intentional.",
                        severity=ValidationSeverity.WARNING,
                        code="CS-040"
                    ))
        return issues
