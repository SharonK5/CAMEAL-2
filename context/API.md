# Context Registry API

## 1. Overview

The Context Registry API provides services for registering, resolving, enriching,
validating, and managing contextual information across the CAMEAL ecosystem.

The Context API enables CAMEAL components to understand the conditions under
which data, knowledge, decisions, and actions exist.

The API serves:

- Source Repository
- Catalog Repository
- Assets Repository
- Knowledge Repository
- Query Engine
- Intelligence Services
- Analytics Engine
- Adaptation Engine
- Governance Services

---

# 2. API Principles

## 2.1 Context-First Design

Every CAMEAL object may be associated with context:


Asset
Knowledge Object
Query
Decision
Workflow
Action


Each object can inherit or resolve contextual dimensions.

---

## 2.2 Core Context Dimensions

Mandatory CAMEAL dimensions:


spatial
temporal
jurisdictional
institutional
operational


Optional extensions:


environmental
socioeconomic
technological
political
cultural
demographic
legal
security
infrastructure


---

# 3. Base API Endpoint

Example:


/api/v1/context


---

# 4. Context Registry APIs


## 4.1 Register Context Definition

### POST


/context/registry


Registers a new context dimension, vocabulary, or rule.

### Request

```yaml
id: environmental
type: dimension

description:
  Climate and ecosystem conditions affecting decisions.

version: 1.0.0

status: active
Response
status: registered

context_id:
  environmental

version:
  1.0.0
5. Context Resolution API
GET Resolve Context
GET /context/resolve/{object_id}

Resolves the complete context associated with an object.

Example:

GET /context/resolve/dataset_era5_temperature

Response:

object_id: dataset_era5_temperature

context:

  spatial:
    country: Kenya
    county: Kakamega

  temporal:
    start: 1990
    end: 2025

  jurisdictional:
    authority:
      - Kenya Meteorological Department

  institutional:
    owner:
      - Copernicus CDS

  operational:
    usage:
      - climate_analysis

confidence:
  score: 0.94
6. Context Enrichment API
POST Enrich Object Context
POST /context/enrich

Adds missing context dimensions.

Request:

object_id:
  asset_001

existing_context:

  spatial:
    country: Kenya

requested_dimensions:

  - temporal
  - institutional

Response:

object_id:
  asset_001

enriched_context:

  spatial:
    country: Kenya

  temporal:
    period:
      2020-2025

  institutional:
    owner:
      Ministry of Agriculture

changes:
  - temporal_added
  - institutional_added
7. Context Validation API
POST Validate Context
POST /context/validate

Checks completeness, consistency, and compliance.

Request:

object_id:
  document_001

context:

  spatial:
    country: Kenya

  temporal:
    year: 2025

Response:

valid: false

errors:

  - missing:
      institutional

  - missing:
      provenance
8. Context Inference API
POST Infer Context
POST /context/infer

Uses rules and relationships to derive additional context.

Example:

Input:

asset:

  domain:
    climate

  source:
    IPCC

Output:

inferred_context:

  environmental:
    climate

  institutional:
    international_organization

  temporal:
    policy_period
9. Context Conflict Resolution API
POST Resolve Conflict
POST /context/conflicts/resolve

Handles conflicting context information.

Request:

conflict:

  dimension:
    jurisdictional

values:

  - Kenya
  - Uganda

priority_rule:

  authoritative_source

Response:

resolution:

  selected:
    Kenya

reason:

  Higher authority source selected
10. Context Query API
Search Context
GET /context/search

Example:

GET /context/search?
dimension=spatial&
value=Kakamega

Response:

results:

  - object_id:
      climate_dataset_001

    context_match:
      spatial
11. Context Versioning API
Get Context Version
GET /context/version/{dimension}

Example:

GET /context/version/spatial

Response:

dimension:
  spatial

version:
  1.2.0

status:
  active
12. Context Events

The Context Registry publishes events:

context.created

context.updated

context.resolved

context.conflict.detected

context.validation.failed

context.version.changed

Example:

event:
  context.updated

object:
  dataset_001

timestamp:
  2026-07-28T12:00:00Z
13. Service Interfaces
Context Resolver

Purpose:

Resolve complete context for any CAMEAL object
Context Enrichment Service

Purpose:

Add missing contextual dimensions
Context Validation Service

Purpose:

Ensure context completeness and quality
Context Inference Service

Purpose:

Derive implicit context relationships
14. Security Requirements

All API access must enforce:

Authentication
Authorization
Encryption
Audit Logging
Data Provenance
Policy Enforcement

Security integration:

Context API
      |
      v
Security Layer
      |
      ├── Identity
      ├── Access Control
      ├── Permissions
      └── Audit
15. Integration Contracts
Catalog Repository

Provides:

Asset metadata
Asset identifiers
Source information
Knowledge Repository

Consumes:

Resolved context
Context relationships
Context provenance
Query Engine

Uses:

Context filtering
Context-aware retrieval
Context-based reasoning
Intelligence Layer

Uses:

Context signals
Temporal changes
Risk conditions
16. API Versioning

Current version:

v1

Compatibility policy:

Backward compatible minor releases
Major version changes require migration
17. Health Endpoints
GET /context/health

GET /context/status

GET /context/metrics
