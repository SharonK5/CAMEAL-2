"""
CAMEAL Context Spatial Validator

Responsibilities:
- Validate spatial context integrity
- Validate ontology membership
- Validate hierarchy completeness after enrichment
- Validate coordinates and confidence

Non-responsibilities:
- Does not infer missing locations
- Does not enrich context
- Does not mutate context
"""

from typing import Dict, Any, List, Optional

from .base_validator import BaseValidator
from .validation_report import ValidationIssue, ValidationSeverity

from context.ontology.ontology_service import ContextOntologyService
from context.engine.stages import ContextStage


class SpatialValidator(BaseValidator):

    name = "SpatialValidator"

    SPATIAL_ENTITY_FIELDS = {
        "country",
        "region",
        "county",
        "sub_county",
        "ward",
        "village",
        "district",
        "municipality",
        "city",
        "location",
    }

    def __init__(
        self,
        ontology_service: Optional[ContextOntologyService] = None,
        confidence_threshold: float = 0.85,
        validation_stage: ContextStage = ContextStage.ENRICHED,
    ):
        self.ontology_service = ontology_service
        self.confidence_threshold = confidence_threshold
        self.validation_stage = validation_stage


    def validate(
        self,
        context: Dict[str, Any]
    ) -> List[ValidationIssue]:

        issues = []

        spatial = context.get("spatial")

        if not spatial:

            if self.validation_stage == ContextStage.RAW:
                return issues

            issues.append(
                ValidationIssue(
                    validator=self.name,
                    field="spatial",
                    message="Spatial context unavailable after enrichment.",
                    severity=ValidationSeverity.WARNING,
                    code="SP-001",
                )
            )

            return issues


        # Validate ontology membership
        if self.ontology_service:
            self._validate_registry_entries(
                spatial,
                issues
            )


        # Only validate hierarchy after enrichment
        if self.validation_stage in (
            ContextStage.ENRICHED,
            ContextStage.VALIDATED,
        ):
            self._validate_hierarchy(
                spatial,
                issues
            )


        self._validate_coordinates(
            spatial,
            issues
        )

        self._validate_confidence(
            spatial,
            issues
        )

        return issues



    def _validate_registry_entries(
        self,
        spatial: Dict[str, Any],
        issues: List[ValidationIssue],
    ):

        for field, value in spatial.items():

            if field not in self.SPATIAL_ENTITY_FIELDS:
                continue

            if not isinstance(value, str):
                continue


            if not self._entity_exists(value):

                issues.append(
                    ValidationIssue(
                        validator=self.name,
                        field=f"spatial.{field}",
                        message=(
                            f"'{value}' is not a registered "
                            "spatial entity."
                        ),
                        severity=ValidationSeverity.ERROR,
                        code="SP-030",
                    )
                )



    def _validate_hierarchy(
        self,
        spatial: Dict[str, Any],
        issues: List[ValidationIssue],
    ):

        if not self.ontology_service:
            return


        for field, value in spatial.items():

            if field not in self.SPATIAL_ENTITY_FIELDS:
                continue

            if not isinstance(value, str):
                continue

            if not self._entity_exists(value):
                continue


            ancestors = self.ontology_service.get_ancestors(value)


            for ancestor in ancestors:

                info = self.ontology_service.get_entity(
                    ancestor
                )

                if not info:
                    continue


                ancestor_type = info.get("type")


                if (
                    ancestor_type
                    and ancestor_type not in spatial
                ):

                    issues.append(
                        ValidationIssue(
                            validator=self.name,
                            field="spatial",
                            message=(
                                f"Missing ancestor '{ancestor}' "
                                f"({ancestor_type}) for '{value}'."
                            ),
                            severity=ValidationSeverity.WARNING,
                            code="SP-050",
                        )
                    )

                    break



    def _validate_coordinates(
        self,
        spatial: Dict[str, Any],
        issues: List[ValidationIssue],
    ):

        coords = spatial.get("coordinates")

        if not coords:
            return


        lat = coords.get("latitude")
        lon = coords.get("longitude")


        if lat is None or lon is None:

            issues.append(
                ValidationIssue(
                    validator=self.name,
                    field="spatial.coordinates",
                    message="Incomplete coordinate pair.",
                    severity=ValidationSeverity.WARNING,
                    code="SP-040",
                )
            )

            return


        if not (-90 <= lat <= 90):

            issues.append(
                ValidationIssue(
                    validator=self.name,
                    field="spatial.coordinates.latitude",
                    message=f"Invalid latitude: {lat}",
                    severity=ValidationSeverity.ERROR,
                    code="SP-041",
                )
            )


        if not (-180 <= lon <= 180):

            issues.append(
                ValidationIssue(
                    validator=self.name,
                    field="spatial.coordinates.longitude",
                    message=f"Invalid longitude: {lon}",
                    severity=ValidationSeverity.ERROR,
                    code="SP-042",
                )
            )



    def _validate_confidence(
        self,
        spatial: Dict[str, Any],
        issues: List[ValidationIssue],
    ):

        confidence = spatial.get("confidence")

        if confidence is None:
            return


        if confidence < self.confidence_threshold:

            issues.append(
                ValidationIssue(
                    validator=self.name,
                    field="spatial.confidence",
                    message=(
                        f"Spatial confidence below threshold: "
                        f"{confidence}"
                    ),
                    severity=ValidationSeverity.WARNING,
                    code="SP-061",
                )
            )



    def _entity_exists(
        self,
        entity: str
    ) -> bool:

        """
        Compatibility wrapper.
        Supports current ontology implementations.
        """

        if hasattr(
            self.ontology_service,
            "exists"
        ):
            return self.ontology_service.exists(entity)


        if hasattr(
            self.ontology_service,
            "registry"
        ):
            return self.ontology_service.registry.has_entity(
                entity
            )


        return False
