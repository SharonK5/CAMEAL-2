#!/usr/bin/env python3
"""
Debug integration test – prints all issues.
"""

import sys
from pathlib import Path
from typing import Dict, Any

from context.registry.registry_service import RegistryService
from context.ontology.ontology_service import ContextOntologyService
from context.validators.context_validator import ContextValidator
from context.manager import ContextBuilder, ContextManager, ContextService
from context.infrastructure.cache.context_cache import ContextCache


def get_registry_and_ontology():
    registry_dir = Path(__file__).parent / "tests/fixtures/registry"
    if not registry_dir.exists():
        raise FileNotFoundError(f"Registry directory not found: {registry_dir}")
    registry = RegistryService(registry_dir)
    ontology = ContextOntologyService(registry)
    return registry, ontology


def create_manager():
    registry, ontology = get_registry_and_ontology()
    validator = ContextValidator(
        registry_service=registry,
        ontology_service=ontology,
        schema={},
        confidence_threshold=0.70,
        strict_mode=True,
        stop_on_error=False,
    )
    builder = ContextBuilder(registry, ontology)
    cache = ContextCache(default_ttl_seconds=60)
    manager = ContextManager(builder=builder, validator=validator, cache=cache)
    service = ContextService(manager=manager)
    return service, cache


def sample_complete() -> Dict[str, Any]:
    return {
        # Root-level fields
        "confidence": 0.96,  # <-- added
        "provenance": {      # <-- root provenance also required
            "source": "Document Text",
            "timestamp": "2026-07-29T12:00:00Z",
        },

        "spatial": {
            "country": "Kenya",
            "region": "Western",
            "county": "Kakamega County",
            "sub_county": "Lugari Sub-County",
            "location": "Lugari Sub-County",
            "confidence": 0.95,
            "provenance": {   # <-- added
                "source": "Document Text",
                "timestamp": "2026-07-29T12:00:00Z",
            },
        },
        "temporal": {
            "valid_from": "2025-01-01",
            "valid_to": "2030-12-31",  # <-- fixed expiry
            "temporal_type": "current",
            "confidence": 0.98,
            "provenance": {   # optional, but adding it
                "source": "Document Text",
                "timestamp": "2026-07-29T12:00:00Z",
            },
        },
        "jurisdictional": {
            "country": "Kenya",
            "level": "county",
            "name": "Kakamega County",
            "area": "Kakamega County",
            "authority": "County Government of Kakamega",
            "parent": "Kenya",
            "confidence": 0.95,
            "provenance": {
                "source": "Context Ontology",
                "timestamp": "2026-07-29T12:00:00Z",
            },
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
            "provenance": {   # <-- added
                "source": "Document Text",
                "timestamp": "2026-07-29T12:00:00Z",
            },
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
            "provenance": {   # <-- added
                "source": "Document Text",
                "timestamp": "2026-07-29T12:00:00Z",
            },
        },
        "environmental": {
            "location": "Kakamega County",
            "observed_at": "2026-07-01",
            "ecosystem": "agroecosystem",
            "indicators": {"rainfall": {"value": 450, "unit": "mm"}},
            "confidence": 0.90,
            "provenance": {
                "source": "Document Text + Context Registry",
                "timestamp": "2026-07-29T12:00:00Z",
            },
        },
        "metadata": {
            "registry_version": "1.0.0",
            "schema_version": "1.0.0",
            "ontology_version": "1.0.0",
        },
    }


def test_scenario(name: str, raw_data: Dict, expected_valid: bool):
    print(f"\n--- {name} ---")
    service, _ = create_manager()
    result = service.process(raw_data, evidence_type="project_report")

    print(f"  Valid : {result['valid']}")
    print(f"  Status: {result['status']}")
    print(f"  Quality: {result.get('report', {}).get('confidence_score', 'N/A')}")
    print("  Issues:")
    for issue in result.get('report', {}).get('issues', []):
        print(f"    [{issue['severity']}] {issue['validator']}: {issue['field']} – {issue['message']} (code {issue['code']})")

    assert result['valid'] == expected_valid, f"Expected valid={expected_valid}, got {result['valid']}"
    print("  ✅ Assertion passed.")


def main():
    print("=" * 70)
    print("Debug: Complete Context")
    test_scenario("Complete Context", sample_complete(), True)


if __name__ == "__main__":
    sys.exit(main())
