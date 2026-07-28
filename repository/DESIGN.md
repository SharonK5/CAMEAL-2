# CAMEAL Repository Layer – Design Document

**Version:** 1.0.0  
**Status:** Design Baseline  
**Owner:** CAMEAL Core Architecture Team  
**Last Updated:** 2026-07-21  

---

## 1. Purpose

This document records the design decisions, patterns, trade‑offs, and implementation strategies for the CAMEAL Repository Layer. It serves as the authoritative reference for:

- Why the architecture was designed the way it is
- How to implement new repositories
- How to extend the layer for new sectors
- How to test and maintain the repository layer

The Repository Layer is not merely a storage abstraction. It is a **governed knowledge and decision memory foundation** that enables CAMEAL to operate as a trustworthy, adaptive, AI‑enabled decision‑support system.

---

## 2. Design Principles

The Repository Layer is guided by the following principles:

| Principle | Description |
|-----------|-------------|
| **Provenance First** | Every object must be traceable to its source, ownership, and history. |
| **Separation of Concerns** | Repositories store and retrieve; engines analyse and generate. |
| **Event‑Driven** | State changes are published as events for loose coupling and auditability. |
| **Governance by Design** | Metadata, lineage, and human oversight are embedded, not added later. |
| **Sector Agnostic** | Core repositories are domain‑neutral; sectors provide configurations. |
| **Testability** | Repositories are designed for unit and integration testing with mocks. |
| **Extensibility** | New sectors, data types, and storage backends can be added without changing core logic. |

---

## 3. Architectural Decisions

### 3.1 Repository Pattern

**Decision:** Use the Repository Pattern as the primary persistence abstraction.

**Rationale:** Business logic should not depend on storage details. Repositories provide a stable interface between domain services and storage infrastructure.

**Implementation:** Every repository implements the `Repository` ABC:

```python
class Repository(ABC):
    def get(self, id: str) -> Optional[Dict]
    def store(self, obj: Dict) -> str
    def search(self, query: Dict) -> List[Dict]
    def delete(self, id: str) -> bool
    def start(self) -> None
    def stop(self) -> None
    def health(self) -> HealthStatus
Alternatives Considered: Direct database access (rejected due to coupling), Active Record (rejected due to mixing persistence and domain logic).

3.2 Storage Abstraction
Decision: Storage backends are abstracted via kernel Providers (e.g., StorageProvider, VectorProvider, GraphProvider).

Rationale: Different data types require different storage mechanisms. Abstraction allows swapping backends without changing repository logic.

Mapping:

Data Type	Storage Provider
Raw files (PDF, DOCX, images)	StorageProvider (object storage)
Structured metadata	SQL/NoSQL via Repository internal stores
Embeddings	VectorProvider
Relationships	GraphProvider
ML Models	ModelProvider
Implementation: Repositories use provider interfaces and never reference concrete storage implementations directly.

3.3 Event‑Driven Communication
Decision: Repositories publish events on state changes (created, updated, deleted, validated, etc.).

Rationale: Events enable loose coupling, asynchronous workflows, audit trails, and integration with monitoring and governance services.

Implementation: Events are published via the kernel’s EventBus.

Example Event:

python
Copy
Download
@dataclass
class RepositoryEvent:
    repository_name: str
    entity_id: str
    event_type: str  # created, updated, deleted, validated, etc.
    timestamp: datetime
    payload: Optional[Dict] = None
Alternatives Considered: Direct service calls (rejected due to tight coupling), polling (rejected due to inefficiency).

3.4 Metadata‑First Design
Decision: Metadata (provenance, lineage, governance) is a first‑class concern, not an afterthought.

Rationale: CAMEAL’s trustworthiness depends on traceability. Every object must be able to answer: Where did this come from? Who created it? What influenced it?

Implementation: Every entity inherits from BaseEntity which includes provenance, lineage, and governance fields. The MetadataRepository provides additional governance records.

Example:

python
Copy
Download
@dataclass
class BaseEntity:
    id: str
    created_at: datetime
    updated_at: datetime
    version: str
    status: EntityStatus
    metadata: Dict
    tags: List[str]
    provenance: Dict  # source, source_id, ingested_by, etc.
3.5 Separation of Storage and Execution
Decision: Repositories do not perform analytics, prediction, or decision‑making. They store the outputs of these processes.

Rationale: This preserves the single‑responsibility principle and keeps the repository layer focused on persistence and retrieval.

Flow:

text
Copy
Download
Analytics Engine (executes)
       │
       │ produces
       ▼
AnalyticsRepository (stores)
Example: AnalyticsRepository stores Analysis, PredictionResult, and Scenario objects, but does not contain methods like run_prediction().

3.6 Sector Adaptation via Configuration
Decision: Sector‑specific behaviour (validators, parsers, schemas) is injected via SectorConfig, not hard‑coded.

Rationale: CAMEAL serves multiple sectors (agriculture, climate, health, governance). The core repository logic should remain unchanged across sectors.

Implementation: Repositories accept an optional SectorConfig at instantiation. The config provides custom validators, parsers, metadata schemas, and default tags.

Example:

python
Copy
Download
agriculture_sector = SectorConfig(
    name="agriculture",
    metadata_schema={"crop_type": {"type": "string", "required": True}},
    validators=["sectors.agriculture.validators.AgricultureValidator"],
    default_tags=["agriculture", "food_security"]
)
raw_repo = RawRepository(storage, sector=agriculture_sector)
3.7 Human Governance Integration
Decision: HITL and HOTL are built into the governance repository, not added as afterthoughts.

Rationale: CAMEAL is designed for trustworthy AI, which requires explicit human oversight.

Implementation: GovernanceRepository stores HITLReview, HOTLSupervision, DecisionPolicy, and EscalationRule objects. Services check these rules before proceeding with decisions.

Example Flow:

text
Copy
Download
AI Recommendation
       │
       ▼
Governance Check (confidence, risk)
       │
       ▼
If required → HITL Review stored in GovernanceRepository
       │
       ▼
Approval recorded
4. Implementation Patterns
4.1 Repository Registry
Pattern: A central registry (RepositoryRegistry) stores all repository instances.

Purpose: Enables dependency injection, service discovery, and health monitoring.

Usage:

python
Copy
Download
RepositoryRegistry.register("raw", raw_repo)
repo = RepositoryRegistry.get("evidence")
4.2 Repository Factory
Pattern: A factory (RepositoryFactory) creates repository instances with correct dependencies.

Purpose: Simplifies instantiation and ensures consistent dependency injection.

Usage:

python
Copy
Download
factory = RepositoryFactory(storage_provider, event_bus)
raw_repo = factory.create_raw_repository()
4.3 Event Sourcing (Lightweight)
Pattern: Repositories are not fully event‑sourced, but they publish events for every state change.

Purpose: Provides audit trails, integration with monitoring, and asynchronous workflows without the complexity of full event sourcing.

Trade‑off: We sacrifice the ability to fully reconstruct state from events in exchange for simplicity and performance.

4.4 Pagination and Filtering
Pattern: search() and list() methods accept query dictionaries with pagination parameters (limit, offset).

Purpose: Supports large datasets without overwhelming clients.

Example Query:

python
Copy
Download
results = repo.search({
    "domain": "agriculture",
    "jurisdiction": "Kakamega",
    "limit": 50,
    "offset": 0
})
4.5 Health Monitoring
Pattern: Every repository exposes a health() method that returns HealthStatus (HEALTHY, DEGRADED, UNHEALTHY).

Purpose: Enables the kernel’s diagnostics subsystem to monitor repository health.

Implementation:

python
Copy
Download
def health(self) -> HealthStatus:
    if not self._initialized:
        return HealthStatus.UNHEALTHY
    try:
        self._storage.list_files(prefix="")
        return HealthStatus.HEALTHY
    except Exception:
        return HealthStatus.UNHEALTHY
5. Data Persistence Strategy
5.1 In‑Memory vs. Persistent
Decision: Repositories use in‑memory storage for development and testing, with a clear path to persistent storage for production.

Rationale: Simplifies early development and testing. The repository interface abstracts the storage, so the switch to persistent storage is a matter of replacing the internal store.

Production Path: Replace in‑memory dictionaries with database connections (SQLite, PostgreSQL, etc.) and use the kernel’s StorageProvider for file storage.

5.2 Indexing Strategy
Decision: Repositories support basic indexing (by ID, tags, metadata fields) with the option to integrate with external search engines (Elasticsearch, etc.) in the future.

Rationale: Provides efficient search without over‑engineering.

Implementation: search() methods iterate over in‑memory stores. For production, these methods will query indexes or databases.

6. Testing Strategy
6.1 Unit Tests
Scope: Each repository class in isolation.

Approach: Use mock dependencies (mock StorageProvider, mock EventBus). Test CRUD operations, validation, search, and error handling.

Example:

python
Copy
Download
def test_raw_repository_ingest():
    storage = Mock(StorageProvider)
    repo = RawRepository(storage)
    doc_id = repo.ingest_document(...)
    assert repo.get_document(doc_id) is not None
6.2 Integration Tests
Scope: End‑to‑end flows across multiple repositories.

Approach: Use in‑memory storage and test the full lifecycle.

Example: Ingest a document → extract evidence → create knowledge → generate recommendation → store decision.

6.3 Contract Tests
Scope: Ensure all repositories implement the Repository contract.

Approach: Write a single test suite that runs against every repository implementation.

Example:

python
Copy
Download
def test_repository_contract(repo):
    obj = {"id": "test", "data": "value"}
    repo.store(obj)
    assert repo.get("test") == obj
6.4 Sector Tests
Scope: Ensure sector configurations are correctly applied.

Approach: Create a sector configuration with custom validators and parsers, and test that they are invoked.

7. Trade‑Offs
Decision	Benefit	Trade‑Off
In‑memory storage	Faster development and testing	Not production‑ready without replacement
Event‑driven	Loose coupling, auditability	Additional complexity
Metadata‑first	High traceability	Storage overhead
Multiple repositories	Clear boundaries	More components to maintain
Domain‑oriented repos	Sector flexibility	Requires governance discipline
Sector injection	Extensible without core changes	Configuration management overhead
8. Implementation Guidelines for Developers
8.1 Creating a New Repository
Inherit from Repository.

Implement get(), store(), search(), delete(), start(), stop(), health().

Define domain‑specific models.

Emit events on state changes.

Register with RepositoryRegistry.

8.2 Adding a New Sector
Create a SectorConfig with validators, parsers, metadata schema.

Register it with SectorRegistry.

Instantiate repositories with the sector configuration.

8.3 Adding a New Storage Backend
Implement the appropriate provider interface (e.g., StorageProvider).

Inject the provider into the repository factory.

No changes to repository code required.

8.4 Error Handling
Use the provided exceptions (EntityNotFoundError, ValidationError, etc.).

Log errors with context.

Emit failure events where appropriate.

8.5 Event Publishing
Publish events after successful state changes.

Include enough context in the payload for consumers.

Do not rely on events for transactional integrity (they are asynchronous).

9. Summary
The CAMEAL Repository Layer is designed as a governed knowledge and decision memory foundation. It is:

Event‑driven for loose coupling and auditability.

Metadata‑first for traceability and trust.

Sector‑agnostic for extensibility.

Testable at multiple levels.

Separated from intelligence execution.

These design decisions ensure that CAMEAL can function as a trustworthy, adaptive, AI‑enabled decision‑support system across multiple sectors, while maintaining clear boundaries, provenance, and human oversight.

10. Related Documents
ARCHITECTURE.md – What exists and how components relate.

API.md – Public API reference.

EXECUTION_FLOW.md – End‑to‑end flow.

EXTENSION_GUIDE.md – How to extend the repository layer.

text
Copy
Download

---

With `DESIGN.md` frozen, all architectural and design decisions are now recorded. The repository layer is fully specified and ready for implementation.
