# CAMEAL Repository Layer – Architecture

**Version:** 1.0.0  
**Status:** Architecture Baseline  
**Owner:** CAMEAL Core Architecture Team  
**Last Updated:** 2026-07-21

---

## 1. Purpose

The Repository Layer is the institutional memory and knowledge foundation of CAMEAL.

It provides governed storage, retrieval, lineage, and lifecycle management for all information assets used by CAMEAL decision‑support capabilities.

The Repository Layer enables:

- evidence‑based decision support
- explainable analytics
- research workflows
- strategy development
- implementation monitoring
- evaluation and learning
- AI governance

---

## 2. Architectural Position

The Repository Layer sits between CAMEAL intelligence services and underlying storage infrastructure.
Users / Applications
│
▼
CAMEAL Intelligence Services
┌─────────────┐
│ Context │
│ Adaptation │
│ Monitoring │
│ Evaluation │
│ Accountabil.│
│ Decision │
│ HITL / HOTL │
└─────────────┘
│
▼
Repository Layer
┌─────────────────────────────────────────────┐
│ Raw │ Evidence │ Knowledge │ Research │
│ Assessment │ Analytics │ Strategy │
│ Implementation │ Decision │ Evaluation │
│ Learning │ Metadata │ Vector │ Graph │
│ Model │ Query History │ Governance │
└─────────────────────────────────────────────┘
│
▼
Storage Infrastructure
Databases │ Object Storage │ Vector DB
Graph DB │ File Systems │ External Sources

text
Copy
Download

---

## 3. Repository Architecture Principles

### 3.1 Repository as Institutional Memory

Repositories preserve the complete lifecycle of knowledge:
Raw Information
│
▼
Evidence
│
▼
Knowledge
│
▼
Analysis
│
▼
Recommendation Options
│
▼
Decision
│
▼
Strategy
│
▼
Implementation
│
▼
Evaluation
│
▼
Learning

text
Copy
Download

### 3.2 Separation of Concerns

Repositories do **not** perform intelligence processing.

| Responsibility | Owner |
|----------------|-------|
| Storage, retrieval, indexing, lifecycle, provenance | Repository |
| Modelling, prediction, inference, recommendation generation | Analytical Engines |

### 3.3 Provenance First

Every repository object maintains:

- source information
- ownership
- version history
- timestamps
- lineage
- governance metadata

### 3.4 Event‑Driven Communication

Repositories publish lifecycle events associated with asset creation, validation, transformation, governance decisions, and state changes. Events enable loose coupling, scalability, and auditability.

---

## 4. Repository Layers

### Layer 1: Data Acquisition

| Repository | Purpose |
|------------|---------|
| **Raw** | Ingest documents, datasets, images, API data, sensor streams. |

**Responsibilities:**

- ingest external information
- preserve original sources
- validate formats
- maintain source integrity

---

### Layer 2: Evidence & Knowledge

| Repository | Purpose |
|------------|---------|
| **Evidence** | Validated claims, extracted facts, observations. |
| **Knowledge** | Concepts, entities, policies, frameworks. |
| **Research** | Literature, methodologies, citations. |

**Flow:**
Document
│
▼
Extracted Evidence
│
▼
Validated Claim
│
▼
Knowledge Object

text
Copy
Download

---

### Layer 3: Intelligence

| Repository | Purpose |
|------------|---------|
| **Assessment** | Baseline, risk, capacity, impact assessments. |
| **Analytics** | Descriptive, diagnostic, predictive, prescriptive outputs. |
| **Vector** | Embeddings, semantic indexes, retrieval metadata. |
| **Graph** | Knowledge graphs, ontologies, causal models. |
| **Model** | ML models, prompts, evaluation results. |

---

### Layer 4: Decision & Action

| Repository | Purpose |
|------------|---------|
| **Strategy** | Theories of change, frameworks, indicators. |
| **Implementation** | Programs, projects, activities, milestones. |
| **Decision** | Decisions, recommendations, approvals, outcomes. |

**Flow:**
Insight
│
▼
Recommendation Options
│
▼
Decision
│
▼
Strategy
│
▼
Implementation
│
▼
Outcome

text
Copy
Download

---

### Layer 5: Learning & Governance

| Repository | Purpose |
|------------|---------|
| **Evaluation** | Monitoring results, lessons learned, recommendations. |
| **Learning** | Feedback, adaptation history, improvement actions. |
| **Metadata** | Provenance, lineage, audit, compliance. |
| **Governance** | Context models, adaptation rules, HITL/HOTL controls. |
| **Query History** | Queries, responses, feedback, audit. |

---

## 5. Repository Request Lifecycle

A typical request through the repository layer:
User Request
│
▼
Security Layer
(authentication, authorisation, policy check)
│
▼
Query History Repository
(log request metadata)
│
▼
Context Engine
(understand domain, jurisdiction, constraints)
│
▼
Evidence Repository
(retrieve validated evidence)
│
▼
Knowledge Repository
(resolve concepts and relationships)
│
▼
Analytics / Model Repository
(generate insights)
│
▼
Governance Repository
(apply rules and thresholds)
│
▼
HITL/HOTL Review
(if required)
│
▼
Decision Repository
(store recommendation/decision)
│
▼
Query History Repository
(store response and feedback)

text
Copy
Download

---

## 6. Repository Interaction Rules

Repositories should not bypass lifecycle controls.

**Allowed transitions:**

- Raw → Evidence
- Evidence → Knowledge
- Knowledge → Analytics
- Analytics → Strategy
- Analytics → Decision
- Strategy → Implementation
- Decision → Evaluation
- Evaluation → Learning

All transitions must generate:

- metadata updates
- provenance records
- repository events

**Disallowed shortcuts:**  
(e.g., Analytics → Database without provenance) are prohibited to preserve traceability.

---

## 7. Core Repository Dependencies
Base Repository Interface
│
├── Metadata Services
├── Event Bus
├── Security Layer
├── Storage Provider
├── Search Services
└── Monitoring Services

text
Copy
Download

---

## 8. Cross‑Cutting Services

### 8.1 Metadata and Provenance

Every repository object contains:

- identifier
- version
- timestamp
- source
- ownership
- lineage

**Example Lineage:**
Recommendation
│
▼
Prediction Model
│
▼
Dataset
│
▼
Original Source

text
Copy
Download

### 8.2 Security, Governance and Accountability

Repositories integrate with:

- authentication
- authorisation
- access control
- audit logging
- compliance monitoring
- decision accountability

Accountability mechanisms capture:

- who accessed information
- who approved decisions
- what evidence supported actions
- what models generated recommendations
- what human reviews occurred

### 8.3 Monitoring

Each repository exposes:

- health status
- availability
- storage status
- operation metrics
- dependency status

**Example Health Report:**

```json
{
  "repository": "evidence_repository",
  "status": "healthy",
  "objects": 250000,
  "last_sync": "2026-07-21",
  "errors": 0
}
9. External Data and API Integration
The Raw Repository provides controlled ingestion interfaces for:

REST APIs

databases

sensor systems

external datasets

institutional platforms

External data flow:

text
Copy
Download
External Source
      │
      ▼
API Connector
      │
      ▼
Raw Repository
      │
      ▼
Validation
      │
      ▼
Evidence Extraction
      │
      ▼
CAMEAL Intelligence Pipeline
10. Sector Adaptation Architecture
CAMEAL supports multiple sectors through the SectorRegistry.

text
Copy
Download
Sector Registry
     │
     ├── Agriculture Configuration
     ├── Climate Configuration
     ├── Health Configuration
     ├── Governance Configuration
     └── Mobility Configuration
Each sector provides:

schemas

validators

parsers

ontologies

indicators

assessment rules

The core repository architecture remains unchanged when new sectors are added.

11. Human Governance Integration
11.1 HITL (Human‑in‑the‑Loop)
Human approval required for:

high‑risk decisions

conflicting evidence

low‑confidence outputs

Flow:

text
Copy
Download
AI Recommendation
       │
       ▼
Confidence Check
       │
       ▼
Human Review
       │
       ▼
Approved Decision
11.2 HOTL (Human‑on‑the‑Loop)
Humans supervise:

system behaviour

model performance

operational risks

Alerts are generated when thresholds are exceeded.

12. Governance Boundaries
The Repository Layer does not autonomously approve decisions.

It provides:

evidence availability

traceability

governance metadata

decision history

accountability records

Final authority remains with:

authorised decision makers

governance bodies

designated human reviewers

The system supports decisions; it does not replace institutional responsibility.

13. Architecture Summary
The CAMEAL Repository Layer provides:

text
Copy
Download
Memory
  + Evidence
  + Knowledge
  + Traceability
  + Governance
  + Learning
It enables the full CAMEAL lifecycle:

text
Copy
Download
Context
   │
   ▼
Evidence
   │
   ▼
Intelligence
   │
   ▼
Decision
   │
   ▼
Action
   │
   ▼
Evaluation
   │
   ▼
Adaptation
   │
   ▼
Learning
The Repository Layer is the foundation that allows CAMEAL to function as a trustworthy, adaptive, AI‑enabled decision‑support system.

14. Repository Inventory
#	Repository	Layer
1	Raw	Data Acquisition
2	Evidence	Evidence & Knowledge
3	Knowledge	Evidence & Knowledge
4	Research	Evidence & Knowledge
5	Assessment	Intelligence
6	Analytics	Intelligence
7	Vector	Intelligence
8	Graph	Intelligence
9	Model	Intelligence
10	Strategy	Decision & Action
11	Implementation	Decision & Action
12	Decision	Decision & Action
13	Evaluation	Learning & Governance
14	Learning	Learning & Governance
15	Metadata	Learning & Governance
16	Governance	Learning & Governance
17	Query History	Learning & Governance
15. Related Documents
README.md – Overview and usage

DESIGN.md – Design decisions and trade‑offs

API.md – Public API reference

EXECUTION_FLOW.md – End‑to‑end execution walkthrough

EXTENSION_GUIDE.md – How to extend repositories for new sectors

text
Copy
Download

---

## 🧠 Next: DESIGN.md

With `ARCHITECTURE.md` frozen, the next logical document is **DESIGN.md**, which will capture:

- Key design decisions (e.g., why we chose event‑driven, why provenance is embedded, why separation of concerns)
- Trade‑offs (e.g., in‑memory vs. persistent, synchronous vs. asynchronous events)
- Design patterns used (Repository, Factory, Registry, Event Sourcing, etc.)
- Implementation guidelines for developers
