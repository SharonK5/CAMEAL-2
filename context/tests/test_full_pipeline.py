#!/usr/bin/env python3
"""
Full pipeline test for CAMEAL Context Validation.

This script:
1. Builds a complete, enriched context object (as per Stages 1-4).
2. Runs the entire validation pipeline (Stage 5) via the ContextValidator.
3. Produces a ValidationReport (Stage 6).
4. Asserts that all validators pass and quality is HIGH.

Expected output: all validators pass, report.status == "PASSED".
"""

import sys
from datetime import datetime, timezone
from typing import Dict, Any

# Adjust import path if needed
from context.validators.context_validator import ContextValidator
from context.validators.validation_report import ValidationStatus


def build_sample_context() -> Dict[str, Any]:
    """
    Build a fully enriched context corresponding to the example:
    County: Kakamega, Sub-county: Lugari, Institution: Ministry of Agriculture,
    Environmental: El Niño.
    """
    return {
        # Required root metadata
        "context_id": "DOC-2026-0001",
        "created_at": "2026-07-29T12:00:00Z",
        "source": "Document Text",
        "updated_at": "2026-07-29T12:00:00Z",
        "registry_valid": True,
        "conflicts": [],

        # Root provenance (required by ProvenanceValidator)
        "provenance": {
            "source": "Document Text",
            "timestamp": "2026-07-29T12:00:00Z",
            "version": "1.0.0",
            "provider": "context_registry"
        },

        # Root confidence
        "confidence": 0.96,

        # Metadata for version validator
        "metadata": {
            "context_id": "DOC-2026-0001",
            "created_at": "2026-07-29T12:00:00Z",
            "source": "Document Text",
            "provenance": {"source": "Document Text", "timestamp": "2026-07-29T12:00:00Z"},
            "registry_version": "1.0.0",
            "schema_version": "1.0.0",
            "ontology_version": "1.0.0"
        },

        # ---------- SPATIAL ----------
        "spatial": {
            "country": "Kenya",
            "county": "Kakamega County",
            "sub_county": "Lugari Sub-County",
            "location": "Lugari",
            "location_type": "administrative",
            "confidence": 0.95,
            "provenance": {"source": "Document Text", "timestamp": "2026-07-29T12:00:00Z"}
        },

        # ---------- TEMPORAL ----------
        "temporal": {
            "valid_from": "2025-03-01",
            "valid_to": "2025-05-31",
            "temporal_type": "current",
            "granularity": "month",
            "period": "2025-03 to 2025-05",
            "confidence": 0.98,
            "provenance": {"source": "Document Text", "timestamp": "2026-07-29T12:00:00Z"}
        },

        # ---------- JURISDICTIONAL ----------
        "jurisdictional": {
            "country": "Kenya",
            "level": "county",
            "name": "County Government of Kakamega",
            "area": "Kakamega County",
            "authority": "County Government of Kakamega",
            "confidence": 0.95,
            "provenance": {"source": "Context Ontology", "timestamp": "2026-07-29T12:00:00Z"}
        },

        # ---------- INSTITUTIONAL ----------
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

        # ---------- OPERATIONAL ----------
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

        # ---------- ENVIRONMENTAL ----------
        "environmental": {
            "location": "Kakamega",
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
    """Run the full validation pipeline and assert expected outcome."""
    print("=" * 60)
    print("CAMEAL Context Validation – Full Pipeline Test")
    print("=" * 60)

    # 1. Build the context
    context = build_sample_context()
    print("\n✅ Sample context built (enriched, ready for validation).")

    # 2. Instantiate the master validator
    #    We skip schema and registry validation for this test (no external files).
    #    The RegistryValidator will still run but produce warnings (not errors).
    validator = ContextValidator(
        registry_directory=None,  # no registry files – will warn
        schema=None,              # no schema – will skip
        confidence_threshold=0.70,
        strict_mode=True,
        stop_on_error=True
    )

    # 3. Run validation
    print("\n🔄 Running validation pipeline...")
    report = validator.validate(context)

    # 4. Print detailed results
    print("\n📊 Validation Report Summary:")
    print(f"  Status          : {report.status.value}")
    print(f"  Valid?          : {report.is_valid()}")
    print(f"  Quality Score   : {report.confidence_score:.3f}")
    print(f"  Errors          : {len(report.errors)}")
    print(f"  Warnings        : {len(report.warnings)}")
    print(f"  Info            : {len(report.info)}")
    print(f"  Validators run  : {report.validators_run}")

    if report.errors:
        print("\n❌ Errors:")
        for err in report.errors:
            print(f"  - [{err.validator}] {err.field}: {err.message} (code {err.code})")
    if report.warnings:
        print("\n⚠️ Warnings:")
        for warn in report.warnings:
            print(f"  - [{warn.validator}] {warn.field}: {warn.message} (code {warn.code})")
    if report.info:
        print("\nℹ️ Info:")
        for info in report.info:
            print(f"  - [{info.validator}] {info.field}: {info.message} (code {info.code})")

    # 5. Assertions (matches Stage 6 – APPROVED)
    print("\n🔍 Verifying expected outcome...")
    assert report.is_valid(), "Report should be valid (no errors)"
    assert report.status == ValidationStatus.PASSED, "Status should be PASSED"
    assert report.confidence_score >= 0.9, "Quality score should be HIGH (≥ 0.9)"
    assert not report.errors, "No errors should be present"

    print("\n✅ All assertions passed! Validation report matches Stage 6 expectations.")
    print(f"   Context ID : {report.context_id}")
    print(f"   Final status : {report.status.value}")
    print(f"   Quality score: {report.confidence_score:.3f}")

    # Optional: print full report in JSON
    # print("\n📄 Full Report (JSON):")
    # import json
    # print(json.dumps(report.to_dict(), indent=2))

    return 0


if __name__ == "__main__":
    sys.exit(main())
