#!/usr/bin/env python3
"""
Full pipeline test with shared services.
"""

import sys
from pathlib import Path
from typing import Dict, Any

import yaml

from context.validators.context_validator import ContextValidator
from context.registry.registry_service import RegistryService
from context.ontology.ontology_service import ContextOntologyService


def load_registry_service(registry_dir: Path) -> RegistryService:
    return RegistryService(registry_dir)


def build_sample_context() -> Dict[str, Any]:
    return {
        "evidence_type": "project_report",
        "context_id": "DOC-2026-0001",
        "created_at": "2026-07-29T12:00:00Z",
        "source": "Document Text",
        "updated_at": "2026-07-29T12:00:00Z",
        "registry_valid": True,
        "conflicts": [],
        "confidence": 0.96,
        "provenance": {
            "source": "Document Text",
            "timestamp": "2026-07-29T12:00:00Z",
            "version": "1.0.0",
            "provider": "context_registry"
        },
        "metadata": {
            "context_id": "DOC-2026-0001",
            "created_at": "2026-07-29T12:00:00Z",
            "source": "Document Text",
            "provenance": {"source": "Document Text", "timestamp": "2026-07-29T12:00:00Z"},
            "registry_version": "1.0.0",
            "schema_version": "1.0.0",
            "ontology_version": "1.0.0"
        },
        "spatial": {
            "country": "Kenya",
            "region": "Western",
            "county": "Kakamega County",
            "sub_county": "Lugari Sub-County",
            "location": "Lugari Sub-County",
            "location_type": "administrative",
            "confidence": 0.95,
            "provenance": {"source": "Document Text", "timestamp": "2026-07-29T12:00:00Z"}
        },
        "temporal": {
            "valid_from": "2025-03-01",
            "valid_to": "2030-05-31",
            "temporal_type": "current",
            "granularity": "month",
            "period": "2025-03 to 2025-05",
            "confidence": 0.98,
            "provenance": {"source": "Document Text", "timestamp": "2026-07-29T12:00:00Z"}
        },
        "jurisdictional": {
            "country": "Kenya",
            "level": "county",
            "name": "Kakamega County",
            "area": "Kakamega County",
            "authority": "County Government of Kakamega",
            "parent": "Kenya",
            "confidence": 0.95,
            "provenance": {"source": "Context Ontology", "timestamp": "2026-07-29T12:00:00Z"}
        },
        "institutional": {
            "institution_id": "MOALD-001",
            "institution_name": "Ministry of Agriculture and Livestock Development",
            "institution_type": "government",
            "jurisdiction": "Kenya",
            "role": "implementer",
            "operating_area": ["Kakamega County"],
            "organization": "Ministry of Agriculture and Livestock Development",
            "confidence": 0.95,
            "provenance": {"source": "Document Text", "timestamp": "2026-07-29T12:00:00Z"}
        },
        "operational": {
            "operation_type": "implementation",
            "process": "Agricultural Extension",
            "actor": "Ministry of Agriculture",
            "status": "active",
            "frequency": "monthly",
            "sector": "Agriculture",
            "activity": "Extension Services",
            "confidence": 0.90,
            "provenance": {"source": "Document Text", "timestamp": "2026-07-29T12:00:00Z"}
        },
        "environmental": {
            "location": "Kakamega County",
            "observed_at": "2026-07-01",
            "ecosystem": "agroecosystem",
            "indicators": {
                "rainfall": {"value": 450, "unit": "mm"}
            },
            "hazard": "Heavy Rainfall",
            "driver": "El Niño",
            "confidence": 0.90,
            "provenance": {"source": "Document Text + Context Registry", "timestamp": "2026-07-29T12:00:00Z"}
        }
    }


def main():
    print("=" * 60)
    print("CAMEAL Context Validation – Consolidated Architecture")
    print("=" * 60)

    # Locate registry
    script_dir = Path(__file__).parent
    registry_dir = script_dir / "tests" / "fixtures" / "registry"
    if not registry_dir.exists():
        print(f"❌ Registry directory not found: {registry_dir}")
        return 1

    # Load services
    registry_service = load_registry_service(registry_dir)
    # Build ontology from registry data
    # We'll adapt ontology service to use registry service
    # For simplicity, we'll use the registry service directly
    # But we need an ontology service that can answer contains()
    # Since registry_service has is_contained_in, we can create a wrapper
    # Or we can instantiate ontology with registry data
    # Let's create a simple adapter
    class OntologyAdapter(ContextOntologyService):
        def __init__(self, registry: RegistryService):
            self.registry = registry
        def contains(self, parent: str, child: str) -> bool:
            return self.registry.is_contained_in(parent, child)
        def get_parent(self, entity: str):
            return self.registry.get_parent(entity)
        def get_ancestors(self, entity: str):
            return self.registry.get_ancestors(entity)

    ontology_service = OntologyAdapter(registry_service)

    # Build context
    context = build_sample_context()
    print("\n✅ Sample context built.")

    # Instantiate master validator
    validator = ContextValidator(
        registry_service=registry_service,
        ontology_service=ontology_service,
        schema=None,
        confidence_threshold=0.70,
        strict_mode=True,
        stop_on_error=False
    )

    # Run validation
    print("\n🔄 Running validation pipeline...")
    report = validator.validate(context)

    # Print summary
    print("\n📊 Validation Report Summary:")
    print(f"  Status          : {report.status.value}")
    print(f"  Valid?          : {report.is_valid()}")
    print(f"  Quality Score   : {report.confidence_score:.3f}")
    errors = report.errors
    warnings = report.warnings
    infos = report.info
    print(f"  Errors          : {len(errors)}")
    print(f"  Warnings        : {len(warnings)}")
    print(f"  Info            : {len(infos)}")
    print(f"  Validators run  : {report.validators_run}")

    if report.issues:
        print("\n📋 All Issues:")
        for issue in report.issues:
            print(f"  [{issue.severity.value}] {issue.validator}: {issue.field} – {issue.message} (code {issue.code})")

    # Assert no errors
    assert not errors, f"Found {len(errors)} errors, expected 0."
    print("\n✅ All assertions passed! No critical errors.")
    print(f"   Context ID : {report.context_id}")
    print(f"   Final status : {report.status.value}")
    print(f"   Quality score: {report.confidence_score:.3f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
