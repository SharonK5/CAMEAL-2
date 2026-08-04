README.md# Context Engine Adapters Test Suite

## Overview

This directory contains the automated test suite for the CAMEAL
Context Engine adapters.

Adapters provide controlled integration boundaries between the Context
Engine and external/internal CAMEAL services including:

- Assets Repository
- Knowledge Repository
- Catalog Repository
- Source Repository
- Query Engine
- Context Registry
- Ontology Services

The test suite ensures adapters correctly retrieve, transform,
validate, and expose information required for context resolution.

---

# Testing Objectives

The adapter test suite validates:

- Correct repository integration
- Data transformation accuracy
- Context extraction correctness
- Schema compliance
- Error handling
- Service contract compatibility
- Performance expectations
- Security boundary enforcement

---

# Test Structure


tests/

├── unit/
│
│ Individual adapter behavior tests.
│
│ Examples:
│ - source retrieval
│ - metadata transformation
│ - ontology resolution
│ - validation logic
│
│
├── integration/
│
│ Tests adapter interaction with:
│ - repositories
│ - Context Engine
│ - external services
│
│
├── performance/
│
│ Measures:
│ - response time
│ - throughput
│ - caching efficiency
│
│
└── fixtures/

Reusable test data:

- sample assets
- source metadata
- ontology objects
- context objects
- query examples

---

# Adapter Test Coverage

## Asset Adapter

Tests:

- Asset retrieval
- Asset metadata extraction
- Lifecycle information
- Asset validation
- Transformation into context objects


## Knowledge Adapter

Tests:

- Knowledge object retrieval
- Evidence relationships
- Entity resolution
- Knowledge-context mapping


## Catalog Adapter

Tests:

- Catalog discovery
- Metadata retrieval
- Asset classification
- Schema compatibility


## Source Adapter

Tests:

- Source registry lookup
- Provenance retrieval
- Licensing information
- Source authority scoring


## Query Adapter

Tests:

- Query parsing
- Intent extraction
- Context extraction
- Query enrichment


## Context Adapter

Tests:

- Context object transformation
- Dimension mapping
- Normalization
- Validation


## Registry Adapter

Tests:

- Core dimension loading
- Extension loading
- Registry validation
- Version compatibility


## Ontology Adapter

Tests:

- Entity resolution
- Concept mapping
- Relationship traversal
- Taxonomy classification
- Semantic validation


---

# Running Tests

Run all adapter tests:

```bash
pytest context/engine/adapters/tests

Run unit tests only:

pytest context/engine/adapters/tests/unit

Run integration tests:

pytest context/engine/adapters/tests/integration

Run with coverage:

pytest --cov=context.engine.adapters
Test Requirements

Every adapter should include tests for:

Connection lifecycle
connect()
disconnect()
health_check()
Data retrieval
fetch()
lookup()
search()
Transformation
transform()
serialize()
normalize()
Validation
validate()
schema_check()
error_handling()
Test Data Principles

Fixtures should:

Use synthetic data where possible
Avoid sensitive information
Represent realistic CAMEAL scenarios
Include valid and invalid cases
Cover edge conditions
Integration Expectations

Adapters must:

Respect repository boundaries
Avoid direct cross-repository access
Return standardized objects
Preserve provenance
Support auditability
Quality Gates

An adapter is considered production-ready when:

Unit tests pass
Integration tests pass
Error handling is tested
Contract validation passes
Performance requirements are met
Documentation is updated
