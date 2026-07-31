#!/usr/bin/env python3
"""
Test inference trace and confidence aggregation.
"""

from pathlib import Path
from context.registry.registry_service import RegistryService
from context.ontology.ontology_service import ContextOntologyService
from context.engine import ContextConstructionEngine
from context.manager import ContextManager
from context.validators.context_validator import ContextValidator
from context.infrastructure.cache.context_cache import ContextCache
from context.governance.review_router import ReviewRouter

def main():
    registry_dir = Path(__file__).parent / "tests/fixtures/registry"
    registry = RegistryService(registry_dir)
    ontology = ContextOntologyService(registry)

    # Build components
    engine = ContextConstructionEngine(registry, ontology)
    validator = ContextValidator(registry_service=registry, ontology_service=ontology)
    cache = ContextCache()

    # ContextManager (gate is created internally)
    manager = ContextManager(
        builder=engine,
        validator=validator,
        cache=cache,
    )

    # Raw data with minimal required fields for validation
    raw = {
        "spatial": {
            "sub_county": "Lugari Sub-County"
        },
        "temporal": {
            "reference_date": "2026-07-30",
            "period_type": "current"
        }
    }

    # Use 'interview' evidence type (all dimensions optional)
    result = manager.process(raw, evidence_type="interview")

    # Handle validation failure
    snapshot = result.get("snapshot")
    if snapshot is None:
        print("❌ Validation failed. No snapshot created.")
        report = result.get("report", {})
        for issue in report.get("issues", []):
            print(f"  [{issue['severity']}] {issue['validator']}: {issue['field']} – {issue['message']} (code {issue['code']})")
        return 1

    context = snapshot.get("context", {})

    print("=" * 60)
    print("Enriched Context")
    print("=" * 60)
    print("Spatial:")
    for k, v in context.get("spatial", {}).items():
        print(f"  {k}: {v}")

    print("\nInference Trace:")
    for i, entry in enumerate(context.get("inference_trace", []), 1):
        print(f"  {i}.")
        print(f"    Dimension: {entry['dimension']}")
        print(f"    Added: {entry['field_added']}")
        print(f"    Value: {entry['value']}")
        print(f"    Rule: {entry['rule']}")
        print(f"    Source: {entry['source']}")
        print(f"    Confidence: {entry['confidence']}")

    print("\nConfidence:")
    conf = context.get("confidence", {})
    print(f"  overall: {conf.get('overall')}")
    print(f"  status: {conf.get('status')}")
    print(f"  threshold: {conf.get('threshold')}")
    print(f"  meets_threshold: {conf.get('meets_threshold')}")
    print("  dimensions:")
    for dim, score in conf.get("dimensions", {}).items():
        status = conf.get("dimension_status", {}).get(dim, "unknown")
        print(f"    {dim}: {score} ({status})")
    print("  coverage:")
    print(f"    assessed: {conf.get('coverage', {}).get('assessed_dimensions')}")
    print(f"    total: {conf.get('coverage', {}).get('total_dimensions')}")

    print("\nConfidence Trace (spatial):")
    spatial_trace = conf.get("dimension_traces", {}).get("spatial", [])
    for factor in spatial_trace:
        print(f"  - {factor['factor']}: {factor['score']} (weight: {factor.get('weight', 'N/A')})")

    print("\nGovernance Decision (Policy-Driven):")
    decision = result.get("governance_decision")
    if decision:
        print(f"  decision: {decision['decision']}")
        print(f"  reason: {decision['reason']}")
        print(f"  policy: {decision['policy']['name']} v{decision['policy']['version']}")
        print("  signals:")
        for k, v in decision.get('signals', {}).items():
            print(f"    {k}: {v}")
        print("  provenance:")
        prov = decision.get("provenance", {})
        print(f"    decided_by: {prov.get('decided_by')}")
        print(f"    timestamp: {prov.get('timestamp')}")
        print("    thresholds:")
        for k, v in prov.get('thresholds', {}).items():
            print(f"      {k}: {v}")
        print("    lifecycle_rules:")
        for k, v in prov.get('lifecycle_rules', {}).items():
            print(f"      {k}: {v}")
        if decision.get('review_task'):
            rt = decision['review_task']
            print("  review_task:")
            print(f"    id: {rt['review_id']}")
            print(f"    priority: {rt['priority']}")
            print(f"    status: {rt['status']}")
            print(f"    trigger: {rt['trigger']}")
    else:
        print("  No decision (confidence missing)")

    return 0

if __name__ == "__main__":
    exit(main())
