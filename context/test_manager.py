#!/usr/bin/env python3
"""
Comprehensive integration test for the Context Manager.
"""

import sys
from pathlib import Path
from typing import Dict, Any, Optional

from context.registry.registry_service import RegistryService
from context.ontology.ontology_service import ContextOntologyService
from context.validators.context_validator import ContextValidator
from context.manager import ContextBuilder, ContextManager, ContextService
from context.infrastructure.cache.context_cache import ContextCache
from context.repository.adapters.memory_repository import MemoryRepository
from context.repository.repository_service import RepositoryService


# -------------------------------------------------------------------
# Fixtures
# -------------------------------------------------------------------

def get_registry_and_ontology():
    registry_dir = Path(__file__).parent / "tests/fixtures/registry"
    if not registry_dir.exists():
        raise FileNotFoundError(f"Registry directory not found: {registry_dir}")
    registry = RegistryService(registry_dir)
    ontology = ContextOntologyService(registry)
    return registry, ontology


def create_manager(repository: Optional[RepositoryService] = None):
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
    manager = ContextManager(
        builder=builder,
        validator=validator,
        cache=cache,
        repository=repository,
    )
    service = ContextService(manager=manager)
    return service, cache


# -------------------------------------------------------------------
# Test Scenarios
# -------------------------------------------------------------------

def sample_complete() -> Dict[str, Any]:
    return {
        "confidence": 0.96,
        "provenance": {"source": "Document Text", "timestamp": "2026-07-29T12:00:00Z"},
        "spatial": {
            "country": "Kenya", "region": "Western", "county": "Kakamega County",
            "sub_county": "Lugari Sub-County", "location": "Lugari Sub-County",
            "confidence": 0.95,
            "provenance": {"source": "Document Text", "timestamp": "2026-07-29T12:00:00Z"},
        },
        "temporal": {
            "valid_from": "2025-01-01", "valid_to": "2030-12-31",
            "temporal_type": "current", "confidence": 0.98,
            "provenance": {"source": "Document Text", "timestamp": "2026-07-29T12:00:00Z"},
        },
        "jurisdictional": {
            "country": "Kenya", "level": "county", "name": "Kakamega County",
            "area": "Kakamega County", "authority": "County Government of Kakamega",
            "parent": "Kenya", "confidence": 0.95,
            "provenance": {"source": "Context Ontology", "timestamp": "2026-07-29T12:00:00Z"},
        },
        "institutional": {
            "institution_id": "MOALD-001",
            "institution_name": "Ministry of Agriculture and Livestock Development",
            "institution_type": "government", "jurisdiction": "Kenya",
            "role": "implementer", "operating_area": ["Kakamega County"],
            "organization": "Ministry of Agriculture and Livestock Development",
            "confidence": 0.95,
            "provenance": {"source": "Document Text", "timestamp": "2026-07-29T12:00:00Z"},
        },
        "operational": {
            "operation_type": "implementation", "process": "Agricultural Extension",
            "actor": "Ministry of Agriculture", "status": "active",
            "frequency": "monthly", "sector": "Agriculture",
            "activity": "Extension Services", "confidence": 0.90,
            "provenance": {"source": "Document Text", "timestamp": "2026-07-29T12:00:00Z"},
        },
        "environmental": {
            "location": "Kakamega County", "observed_at": "2026-07-01",
            "ecosystem": "agroecosystem",
            "indicators": {"rainfall": {"value": 450, "unit": "mm"}},
            "confidence": 0.90,
            "provenance": {"source": "Document Text + Context Registry", "timestamp": "2026-07-29T12:00:00Z"},
        },
        "metadata": {
            "registry_version": "1.0.0", "schema_version": "1.0.0", "ontology_version": "1.0.0",
        },
    }


def sample_partial() -> Dict[str, Any]:
    base = sample_complete()
    del base["environmental"]
    return base


def sample_inferred() -> Dict[str, Any]:
    return {
        "confidence": 0.80,
        "provenance": {"source": "Inference Test", "timestamp": "2026-07-29T12:00:00Z"},
        "spatial": {
            "county": "Kakamega County",
            "confidence": 0.80,
            "provenance": {"source": "Inference Test", "timestamp": "2026-07-29T12:00:00Z"},
        },
        "temporal": {
            "valid_from": "2025-01-01", "valid_to": "2030-12-31",
            "confidence": 0.80,
            "provenance": {"source": "Inference Test", "timestamp": "2026-07-29T12:00:00Z"},
        },
        "metadata": {},
    }


def sample_invalid() -> Dict[str, Any]:
    return {
        "confidence": 0.90,
        "provenance": {"source": "Conflict Test", "timestamp": "2026-07-29T12:00:00Z"},
        "spatial": {
            "location": "Nairobi County",
            "confidence": 0.90,
            "provenance": {"source": "Conflict Test", "timestamp": "2026-07-29T12:00:00Z"},
        },
        "jurisdictional": {
            "area": "Mombasa County",
            "confidence": 0.90,
            "provenance": {"source": "Conflict Test", "timestamp": "2026-07-29T12:00:00Z"},
        },
        "temporal": {
            "valid_from": "2025-01-01", "valid_to": "2030-12-31",
            "confidence": 0.90,
            "provenance": {"source": "Conflict Test", "timestamp": "2026-07-29T12:00:00Z"},
        },
        "metadata": {},
    }


# -------------------------------------------------------------------
# Test Runner
# -------------------------------------------------------------------

def test_scenario(name: str, raw_data: Dict, expected_valid: bool, evidence_type: str = "project_report"):
    print(f"\n--- {name} ---")
    service, _ = create_manager()
    result = service.process(raw_data, evidence_type=evidence_type)

    print(f"  Valid : {result['valid']}")
    print(f"  Status: {result['status']}")
    print(f"  Quality: {result.get('report', {}).get('confidence_score', 'N/A')}")
    print("  Issues:")
    for issue in result.get('report', {}).get('issues', []):
        print(f"    [{issue['severity']}] {issue['validator']}: {issue['field']} – {issue['message']} (code {issue['code']})")

    assert result['valid'] == expected_valid, f"Expected valid={expected_valid}, got {result['valid']}"
    print("  ✅ Assertion passed.")
    return result


def test_cache():
    print("\n--- Cache Test ---")
    service, _ = create_manager()
    raw = sample_complete()
    result1 = service.process(raw, evidence_type="project_report")
    cached = service.manager.get(result1['context_id'])
    assert cached is not None, "Context should be in cache"
    assert cached.snapshot_id == result1['snapshot']['snapshot_id'], "Cached snapshot should match"
    print("  ✅ Cache test passed.")


def test_lifecycle():
    print("\n--- Lifecycle Test ---")
    service, _ = create_manager()
    raw = sample_complete()
    result1 = service.process(raw, evidence_type="project_report")
    snap1 = result1['snapshot']
    assert snap1['version'] == "1.0.0", "Initial version should be 1.0.0"
    print("  ✅ Lifecycle test passed.")


def test_persistence():
    print("\n--- Persistence Test ---")
    repo = MemoryRepository()
    repo_service = RepositoryService(repo)
    service, _ = create_manager(repository=repo_service)
    raw = sample_complete()
    result = service.process(raw, evidence_type="project_report")
    assert result['valid'], "Context should be valid"
    # Verify context is saved
    loaded_context = repo_service.load_context(result['context_id'])
    assert loaded_context is not None, "Context should be saved in repository"
    assert loaded_context['context_id'] == result['context_id'], "Context ID mismatch"
    # Verify snapshot is saved
    versions = repo_service.list_versions(result['context_id'])
    assert len(versions) == 1, "Should have one version"
    snap = repo_service.load_snapshot(result['context_id'], versions[0])
    assert snap is not None, "Snapshot should be saved"
    assert snap.context_id == result['context_id'], "Snapshot context ID mismatch"
    print("  ✅ Persistence test passed.")


# -------------------------------------------------------------------
# Main
# -------------------------------------------------------------------

def main():
    print("=" * 70)
    print("CAMEAL Context Manager Integration Tests")
    print("=" * 70)

    test_scenario("Complete Context", sample_complete(), True)
    test_scenario("Partial Context", sample_partial(), True)
    test_scenario("Inferred Context", sample_inferred(), True, evidence_type="interview")
    test_scenario("Invalid Context", sample_invalid(), False)

    test_cache()
    test_lifecycle()
    test_persistence()

    print("\n" + "=" * 70)
    print("All tests passed!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
