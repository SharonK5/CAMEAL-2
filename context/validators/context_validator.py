"""
context_validator.py – master orchestrator

Coordinates validation of CAMEAL context objects.
"""

from typing import Any, Dict, List, Optional

from .base_validator import BaseValidator
from .validation_report import (
    ValidationReport,
    ValidationStatus,
    ValidationSeverity,
)

from .schema_validator import SchemaValidator
from .registry_validator import RegistryValidator
from .spatial_validator import SpatialValidator
from .temporal_validator import TemporalValidator
from .jurisdictional_validator import JurisdictionalValidator
from .institutional_validator import InstitutionalValidator
from .operational_validator import OperationalValidator
from .environmental_validator import EnvironmentalValidator
from .completeness_validator import CompletenessValidator
from .consistency_validator import ConsistencyValidator
from .provenance_validator import ProvenanceValidator
from .confidence_validator import ConfidenceValidator
from .conflict_validator import ConflictValidator
from .quality_validator import QualityValidator
from .version_validator import VersionValidator
from .dependency_validator import DependencyValidator

from context.registry.registry_service import RegistryService
from context.ontology.ontology_service import ContextOntologyService
from context.engine.stages import ContextStage


class ContextValidator:
    """
    Master validation orchestrator.

    Validation responsibilities:
    - Schema compliance
    - Registry existence checks
    - Ontology-based spatial reasoning
    - Dimension completeness
    - Consistency and conflict detection
    - Provenance and quality assessment
    """

    PIPELINE_ORDER = [
        "SchemaValidator",
        "RegistryValidator",
        "SpatialValidator",
        "TemporalValidator",
        "JurisdictionalValidator",
        "InstitutionalValidator",
        "OperationalValidator",
        "EnvironmentalValidator",
        "CompletenessValidator",
        "ConsistencyValidator",
        "DependencyValidator",
        "ProvenanceValidator",
        "ConfidenceValidator",
        "ConflictValidator",
        "VersionValidator",
        "QualityValidator",
    ]

    def __init__(
        self,
        registry_service: RegistryService,
        ontology_service: ContextOntologyService,
        schema: Optional[Dict[str, Any]] = None,
        confidence_threshold: float = 0.70,
        strict_mode: bool = True,
        stop_on_error: bool = False,
    ):
        self.registry_service = registry_service
        self.ontology_service = ontology_service
        self.schema = schema or {}
        self.stop_on_error = stop_on_error

        self.validators = self._build_validators(
            schema=self.schema,
            confidence_threshold=confidence_threshold,
            strict_mode=strict_mode,
        )

    def _build_validators(self, **kwargs) -> Dict[str, BaseValidator]:
        schema = kwargs.get("schema", {})
        conf_threshold = kwargs.get("confidence_threshold", 0.70)
        strict = kwargs.get("strict_mode", True)

        return {

            # Structural validation
            "SchemaValidator": SchemaValidator(schema),

            # Entity existence validation
            "RegistryValidator": RegistryValidator(
                self.registry_service
            ),

            # Ontology-aware spatial reasoning
            "SpatialValidator": SpatialValidator(
                ontology_service=self.ontology_service,
                confidence_threshold=conf_threshold,
                validation_stage=ContextStage.ENRICHED,
            ),

            "TemporalValidator": TemporalValidator(
                allow_future_current=False
            ),

            "JurisdictionalValidator": JurisdictionalValidator(
                registry=None
            ),

            "InstitutionalValidator": InstitutionalValidator(
                registry=None,
                confidence_threshold=conf_threshold,
            ),

            "OperationalValidator": OperationalValidator(
                registry=None,
                confidence_threshold=conf_threshold,
            ),

            "EnvironmentalValidator": EnvironmentalValidator(),

            "CompletenessValidator": CompletenessValidator(),

            "ConsistencyValidator": ConsistencyValidator(
                self.ontology_service
            ),

            "DependencyValidator": DependencyValidator(),

            "ProvenanceValidator": ProvenanceValidator(
                require_per_dimension_provenance=True,
                enforce_required_dimensions=True,
            ),

            "ConfidenceValidator": ConfidenceValidator(
                thresholds=None,
                context_threshold=conf_threshold,
            ),

            "ConflictValidator": ConflictValidator(
                ontology_service=self.ontology_service,
                strict_mode=strict,
            ),

            "VersionValidator": VersionValidator(
                current_registry_version="1.0.0",
                current_schema_version="1.0.0",
                current_ontology_version="1.0.0",
                minimum_supported_version="1.0.0",
            ),

            "QualityValidator": QualityValidator(
                weights=None,
                minimum_score=0.75,
            ),
        }

    def validate(
        self,
        context: Dict[str, Any],
    ) -> ValidationReport:

        report = ValidationReport(
            context_id=context.get(
                "context_id",
                "unknown"
            ),
            registry_version=context.get(
                "metadata",
                {}
            ).get(
                "registry_version"
            ),
        )

        # Determine lifecycle stage
        stage = ContextStage(
            context.get(
                "context_stage",
                ContextStage.RAW.value
            )
        )

        # Adjust spatial validator according to lifecycle
        spatial_validator = self.validators.get(
            "SpatialValidator"
        )

        if spatial_validator:
            if stage in (
                ContextStage.ENRICHED,
                ContextStage.VALIDATED,
            ):
                spatial_validator.validation_stage = (
                    ContextStage.ENRICHED
                )
            else:
                spatial_validator.validation_stage = (
                    ContextStage.RAW
                )

        for validator_name in self.PIPELINE_ORDER:

            validator = self.validators.get(
                validator_name
            )

            if not validator:
                continue

            issues = validator.validate(
                context
            )

            for issue in issues:
                report.add_issue(issue)

            report.add_validator(
                validator_name
            )

            if self.stop_on_error:
                if any(
                    issue.severity in (
                        ValidationSeverity.ERROR,
                        ValidationSeverity.CRITICAL,
                    )
                    for issue in issues
                ):
                    report.status = ValidationStatus.FAILED
                    break

        report.confidence_score = (
            QualityValidator.compute_score(
                report,
                QualityValidator.VALIDATOR_WEIGHTS,
            )
        )

        if report.status not in (
            ValidationStatus.FAILED,
            ValidationStatus.BLOCKED,
        ):

            if any(
                issue.severity in (
                    ValidationSeverity.ERROR,
                    ValidationSeverity.CRITICAL,
                )
                for issue in report.issues
            ):
                report.status = ValidationStatus.FAILED

            elif any(
                issue.severity == ValidationSeverity.WARNING
                for issue in report.issues
            ):
                report.status = ValidationStatus.WARNING

            else:
                report.status = ValidationStatus.PASSED

        return report
