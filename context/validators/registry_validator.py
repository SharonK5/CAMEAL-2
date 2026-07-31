"""
Registry Validator – validates context dimensions against the Context Registry.
"""

from typing import Dict, Any, List
from .base_validator import BaseValidator
from .validation_report import ValidationIssue, ValidationSeverity
from context.registry.registry_service import RegistryService


class RegistryValidator(BaseValidator):
    name = "RegistryValidator"
    DIMENSIONS = {"spatial", "temporal", "jurisdictional", "institutional", "operational", "environmental"}

    def __init__(self, registry_service: RegistryService):
        self.registry = registry_service

    def validate(self, context: Dict[str, Any]) -> List[ValidationIssue]:
        issues = []
        for dimension in self.DIMENSIONS:
            if dimension not in context:
                continue
            dim_data = context[dimension]
            if not dim_data:
                continue

            registry_entries = self.registry.get_dimension(dimension)
            if not registry_entries:
                # Skip warning for temporal; temporal values are often validated by rules, not registry
                if dimension == "temporal":
                    continue
                issues.append(ValidationIssue(
                    validator=self.name,
                    field=dimension,
                    message=f"Registry for '{dimension}' not loaded.",
                    severity=ValidationSeverity.WARNING,
                    code="RG-010"
                ))
                continue

            # Validate values against registry
            if isinstance(dim_data, str):
                if not self.registry.has_entity(dim_data):
                    issues.append(ValidationIssue(
                        validator=self.name,
                        field=dimension,
                        message=f"'{dim_data}' is not a registered {dimension}.",
                        severity=ValidationSeverity.ERROR,
                        code="RG-020"
                    ))
            elif isinstance(dim_data, dict):
                for field, value in dim_data.items():
                    if isinstance(value, str) and self._is_identifier_field(field, dimension):
                        if not self.registry.has_entity(value):
                            issues.append(ValidationIssue(
                                validator=self.name,
                                field=f"{dimension}.{field}",
                                message=f"'{value}' is not a registered {field}.",
                                severity=ValidationSeverity.ERROR,
                                code="RG-030"
                            ))
            elif isinstance(dim_data, list):
                for idx, item in enumerate(dim_data):
                    if isinstance(item, str) and not self.registry.has_entity(item):
                        issues.append(ValidationIssue(
                            validator=self.name,
                            field=f"{dimension}[{idx}]",
                            message=f"'{item}' is not a registered {dimension}.",
                            severity=ValidationSeverity.ERROR,
                            code="RG-040"
                        ))
        return issues

    def _is_identifier_field(self, field: str, dimension: str) -> bool:
        identifiers = {"id", "name", "code", "identifier", "value"}
        return field in identifiers or field.endswith("_id")
