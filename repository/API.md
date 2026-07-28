# CAMEAL Repository Layer – API Reference

**Version:** 1.0.0  
**Status:** API Baseline  
**Owner:** CAMEAL Core Architecture Team  
**Last Updated:** 2026-07-21  

---

## 1. Overview

This document describes the public API of the CAMEAL Repository Layer. It covers:

- Base repository interface
- Each concrete repository
- Data models
- Events
- Exceptions
- Usage examples

All repositories are accessible via the `RepositoryRegistry` or dependency injection. The API is designed to be consistent across all repositories, making the layer easy to extend and use.

---

## 2. Base Repository Interface

All repositories implement the following abstract base class.

### `Repository` (ABC)

```python
class Repository(ABC):
    def __init__(self, sector: Optional[SectorConfig] = None)
    @property
    def sector(self) -> Optional[SectorConfig]
    def start(self) -> None
    def stop(self) -> None
    def health(self) -> HealthStatus
    def get(self, id: str) -> Optional[Dict[str, Any]]
    def store(self, obj: Dict[str, Any]) -> str
    def search(self, query: Dict[str, Any]) -> List[Dict[str, Any]]
    def delete(self, id: str) -> bool
    def exists(self, id: str) -> bool
    def list(self, limit: int = 100, offset: int = 0) -> List[Dict[str, Any]]
Parameters:

sector: optional sector configuration for custom validators, parsers, schemas.

limit, offset: pagination controls for list().

Returns:

start/stop: None.

health: HealthStatus (HEALTHY, DEGRADED, UNHEALTHY).

get: dictionary representation of the entity or None.

store: string identifier of the stored entity.

search: list of dictionaries matching the query.

delete: True if deleted, False if not found.

Exceptions:
EntityNotFoundError, DuplicateEntityError, ValidationError, StorageError, SearchError.

3. Repository Registry
RepositoryRegistry
Central registry for repository instances.

python
Copy
Download
class RepositoryRegistry:
    @classmethod
    def register(cls, name: str, repo: Repository) -> None
    @classmethod
    def get(cls, name: str) -> Optional[Repository]
    @classmethod
    def list(cls) -> Dict[str, Repository]
    @classmethod
    def clear(cls) -> None
Usage:

python
Copy
Download
RepositoryRegistry.register("raw", raw_repository)
repo = RepositoryRegistry.get("evidence")
4. Repository Factory
RepositoryFactory
Factory for creating repository instances with correct dependencies.

python
Copy
Download
class RepositoryFactory:
    def __init__(self, storage_provider: StorageProvider, event_bus: EventBus)
    def create_raw_repository(self, base_path: str = "raw/", sector: Optional[SectorConfig] = None) -> RawRepository
    def create_evidence_repository(self, sector: Optional[SectorConfig] = None) -> EvidenceRepository
    def create_knowledge_repository(self, sector: Optional[SectorConfig] = None) -> KnowledgeRepository
    def create_research_repository(self, sector: Optional[SectorConfig] = None) -> ResearchRepository
    def create_assessment_repository(self, sector: Optional[SectorConfig] = None) -> AssessmentRepository
    def create_analytics_repository(self, sector: Optional[SectorConfig] = None) -> AnalyticsRepository
    def create_strategy_repository(self, sector: Optional[SectorConfig] = None) -> StrategyRepository
    def create_implementation_repository(self, sector: Optional[SectorConfig] = None) -> ImplementationRepository
    def create_decision_repository(self, sector: Optional[SectorConfig] = None) -> DecisionRepository
    def create_evaluation_repository(self, sector: Optional[SectorConfig] = None) -> EvaluationRepository
    def create_learning_repository(self, sector: Optional[SectorConfig] = None) -> LearningRepository
    def create_metadata_repository(self) -> MetadataRepository
    def create_vector_repository(self, sector: Optional[SectorConfig] = None) -> VectorRepository
    def create_graph_repository(self, sector: Optional[SectorConfig] = None) -> GraphRepository
    def create_model_repository(self, sector: Optional[SectorConfig] = None) -> ModelRepository
    def create_query_history_repository(self, sector: Optional[SectorConfig] = None) -> QueryHistoryRepository
    def create_governance_repository(self, sector: Optional[SectorConfig] = None) -> GovernanceRepository
5. Data Models
All entities inherit from BaseEntity.

BaseEntity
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
    metadata: Dict[str, Any]
    tags: List[str]
    provenance: Dict[str, Any]

    def to_dict(self) -> Dict[str, Any]
EntityStatus (Enum):
ACTIVE, ARCHIVED, DELETED, DRAFT, REVIEW, APPROVED

Sector Configuration
python
Copy
Download
@dataclass
class SectorConfig:
    name: str
    description: Optional[str] = None
    metadata_schema: Dict[str, Any] = field(default_factory=dict)
    validators: List[str] = field(default_factory=list)   # class paths
    parsers: Dict[str, str] = field(default_factory=dict) # file_format -> parser_class
    default_tags: List[str] = field(default_factory=list)
    ontology: Optional[str] = None
    indicators: List[str] = field(default_factory=list)
    assessment_rules: List[str] = field(default_factory=list)
6. Concrete Repositories
6.1 RawRepository
Purpose: Ingest and store raw documents and datasets.

Methods:

python
Copy
Download
class RawRepository(Repository):
    def ingest_document(
        self,
        data: bytes,
        filename: str,
        source_type: SourceType,
        file_format: FileFormat,
        metadata: Optional[Dict[str, Any]] = None,
        tags: Optional[List[str]] = None,
        provenance: Optional[Provenance] = None,
    ) -> str

    def get_document(self, id: str) -> Optional[RawDocument]
    def get_document_content(self, id: str) -> Optional[bytes]
    def update_document(self, id: str, updates: Dict[str, Any]) -> bool
    def delete_document(self, id: str) -> bool
    def search_documents(self, query: Dict[str, Any]) -> List[RawDocument]

    def ingest_dataset(self, ...) -> str  # similar to document
    def get_dataset(self, id: str) -> Optional[RawDataset]
    def search_datasets(self, query: Dict[str, Any]) -> List[RawDataset]
Models: RawDocument, RawDataset, SourceType, FileFormat.

6.2 EvidenceRepository
Purpose: Manage validated evidence and claims.

Methods:

python
Copy
Download
class EvidenceRepository(Repository):
    def store_evidence(self, evidence: EvidenceObject) -> str
    def get_evidence(self, id: str) -> Optional[EvidenceObject]
    def validate_evidence(self, id: str, validator: str) -> bool
    def query_evidence(self, query_text: str, filters: Optional[Dict] = None) -> List[EvidenceObject]
    def delete_evidence(self, id: str) -> bool
Models: EvidenceObject, EvidenceClaim.

6.3 KnowledgeRepository
Purpose: Manage domain knowledge: concepts, entities, policies, frameworks.

Methods:

python
Copy
Download
class KnowledgeRepository(Repository):
    def store_concept(self, concept: Concept) -> str
    def get_concept(self, id: str) -> Optional[Concept]
    def search_concepts(self, query: str) -> List[Concept]

    def store_entity(self, entity: Entity) -> str
    def get_entity(self, id: str) -> Optional[Entity]

    def store_policy(self, policy: Policy) -> str
    def store_strategy(self, strategy: Strategy) -> str
    def store_framework(self, framework: Framework) -> str
Models: Concept, Entity, Policy, Strategy, Framework.

6.4 ResearchRepository
Purpose: Support research workflows: questions, literature, methodologies, publications.

Methods:

python
Copy
Download
class ResearchRepository(Repository):
    def create_project(self, project: ResearchProject) -> str
    def get_project(self, id: str) -> Optional[ResearchProject]
    def get_literature(self, query: str) -> List[LiteratureReview]
    def add_citation(self, citation: Citation) -> str
    def synthesize_findings(self, project_id: str) -> List[Dict]
Models: ResearchQuestion, LiteratureReview, Publication, Citation, Methodology.

6.5 AssessmentRepository
Purpose: Manage baseline, risk, capacity, and impact assessments.

Methods:

python
Copy
Download
class AssessmentRepository(Repository):
    def create_assessment(self, assessment: Assessment) -> str
    def get_assessment(self, id: str) -> Optional[Assessment]
    def get_assessment_by_domain(self, domain: str) -> List[Assessment]
    def generate_vulnerability_assessment(self, params: Dict) -> Assessment
Models: Assessment, AssessmentResult, AssessmentFramework, ScoringModel.

6.6 AnalyticsRepository
Purpose: Store analytical outputs (descriptive, diagnostic, predictive, prescriptive).

Methods:

python
Copy
Download
class AnalyticsRepository(Repository):
    def store_analysis(self, analysis: Analysis) -> str
    def get_analysis(self, id: str) -> Optional[Analysis]
    def get_predictions(self, domain: str, limit: int = 10) -> List[PredictionResult]
    def get_scenarios(self, filters: Optional[Dict] = None) -> List[Scenario]
    def get_insights(self, domain: str) -> List[Insight]
Models: Analysis, PredictionResult, Scenario, Insight.

6.7 StrategyRepository
Purpose: Manage strategies, theories of change, frameworks.

Methods:

python
Copy
Download
class StrategyRepository(Repository):
    def create_strategy(self, strategy: Strategy) -> str
    def get_strategy(self, id: str) -> Optional[Strategy]
    def update_framework(self, id: str, framework: Framework) -> bool
    def get_theory_of_change(self, strategy_id: str) -> Optional[TheoryOfChange]
Models: Strategy, TheoryOfChange, Framework, Indicator, Target.

6.8 ImplementationRepository
Purpose: Track implementation plans, activities, milestones, and progress.

Methods:

python
Copy
Download
class ImplementationRepository(Repository):
    def create_program(self, program: Program) -> str
    def get_program(self, id: str) -> Optional[Program]
    def assign_activity(self, program_id: str, activity: Activity) -> str
    def track_progress(self, activity_id: str, progress: Dict) -> bool
    def update_status(self, milestone_id: str, status: str) -> bool
    def get_milestones(self, program_id: str) -> List[Milestone]
Models: Program, Project, Activity, Milestone, ResponsibleActor, StatusUpdate, Resource.

6.9 DecisionRepository
Purpose: Capture decisions, recommendations, approvals, and outcomes.

Methods:

python
Copy
Download
class DecisionRepository(Repository):
    def store_decision(self, decision: Decision) -> str
    def get_decision(self, id: str) -> Optional[Decision]
    def store_recommendation(self, recommendation: Recommendation) -> str
    def get_recommendations(self, decision_id: Optional[str] = None) -> List[Recommendation]
    def update_outcome(self, decision_id: str, outcome: str) -> bool
    def get_decision_history(self, id: str) -> List[DecisionLog]
Models: Decision, Recommendation, Scenario, Assumption, Approval, Outcome, DecisionLog.

6.10 EvaluationRepository
Purpose: Store monitoring results, evaluations, lessons, and recommendations.

Methods:

python
Copy
Download
class EvaluationRepository(Repository):
    def store_evaluation(self, evaluation: Evaluation) -> str
    def get_evaluation(self, id: str) -> Optional[Evaluation]
    def record_lesson(self, lesson: LessonLearned) -> str
    def get_lessons(self, domain: Optional[str] = None) -> List[LessonLearned]
    def get_recommendations(self, evaluation_id: str) -> List[Recommendation]
Models: Evaluation, EvaluationMetric, LessonLearned, Recommendation.

6.11 LearningRepository
Purpose: Capture lessons, feedback, adaptation events, and improvements.

Methods:

python
Copy
Download
class LearningRepository(Repository):
    def store_lesson(self, lesson: Lesson) -> str
    def store_feedback(self, feedback: FeedbackSignal) -> str
    def get_adaptation_history(self, domain: Optional[str] = None) -> List[AdaptationEvent]
    def update_learning_model(self, model_id: str, new_version: str) -> bool
    def get_improvement_actions(self, domain: Optional[str] = None) -> List[ImprovementAction]
Models: Lesson, FeedbackSignal, AdaptationEvent, ImprovementAction, KnowledgeUpdate.

6.12 MetadataRepository
Purpose: Manage provenance, lineage, audit, and governance records.

Methods:

python
Copy
Download
class MetadataRepository(Repository):
    def add_provenance(self, entity_id: str, provenance: Provenance) -> None
    def get_provenance(self, entity_id: str) -> Optional[Dict[str, Any]]
    def add_lineage(self, entity_id: str, lineage: Lineage) -> None
    def get_lineage(self, entity_id: str) -> Optional[Dict[str, Any]]
    def add_audit_entry(self, entry: AuditEntry) -> str
    def get_audit_history(self, entity_id: str) -> List[AuditEntry]
    def add_governance(self, entity_id: str, governance: Governance) -> None
    def get_governance(self, entity_id: str) -> Optional[Dict[str, Any]]
Models: ProvenanceRecord, LineageRecord, GovernanceRecord, AuditEntry.

6.13 VectorRepository
Purpose: Manage embeddings, semantic indexes, and retrieval metadata.

Methods:

python
Copy
Download
class VectorRepository(Repository):
    def index_document(self, document_id: str, content: str, metadata: Optional[Dict] = None) -> str
    def index_batch(self, documents: List[Dict]) -> List[str]
    def query_semantic(self, query_text: str, top_k: int = 10, filter: Optional[Dict] = None) -> List[Dict]
    def get_index(self, index_id: str) -> Optional[SemanticIndex]
    def delete_index(self, index_id: str) -> bool
    def get_retrieval_metadata(self, vector_id: str) -> Optional[Dict]
Models: Embedding, SemanticIndex, RetrievalMetadata.

6.14 GraphRepository
Purpose: Manage knowledge graphs, ontologies, causal models.

Methods:

python
Copy
Download
class GraphRepository(Repository):
    def add_node(self, node: GraphNode) -> str
    def get_node(self, id: str) -> Optional[GraphNode]
    def add_edge(self, edge: GraphEdge) -> str
    def get_edge(self, id: str) -> Optional[GraphEdge]
    def query_graph(self, query: Dict) -> List[Dict]
    def get_ontology(self, name: str) -> Optional[Ontology]
    def delete_node(self, id: str) -> bool
Models: GraphNode, GraphEdge, Ontology, CausalModel.

6.15 ModelRepository
Purpose: Manage ML models, prompts, embedding models, and evaluation results.

Methods:

python
Copy
Download
class ModelRepository(Repository):
    def register_model(self, model: MLModel) -> str
    def get_model(self, id: str) -> Optional[MLModel]
    def get_prompt(self, name: str, version: Optional[str] = None) -> Optional[Prompt]
    def store_evaluation(self, evaluation: ModelEvaluation) -> str
    def get_evaluation_results(self, model_id: str) -> List[ModelEvaluation]
Models: MLModel, Prompt, EmbeddingModel, ModelEvaluation, ModelVersion.

6.16 QueryHistoryRepository
Purpose: Store query history, responses, feedback, and audit.

Methods:

python
Copy
Download
class QueryHistoryRepository(Repository):
    def log_query(self, query: Query) -> str
    def get_history(self, user_id: Optional[str] = None, limit: int = 100) -> List[Query]
    def store_response(self, query_id: str, response: Dict) -> str
    def get_audit_trail(self, query_id: str) -> List[AuditEntry]
    def record_feedback(self, feedback: Feedback) -> str
Models: Query, Response, Feedback, AuditTrail.

6.17 GovernanceRepository
Purpose: Store control mechanisms: context models, adaptation rules, HITL/HOTL records, policies, ethical controls.

Methods:

python
Copy
Download
class GovernanceRepository(Repository):
    def store_context_model(self, model: ContextModel) -> str
    def get_context_model(self, id: str) -> Optional[ContextModel]
    def store_adaptation_rule(self, rule: AdaptationRule) -> str
    def get_adaptation_rules(self, domain: Optional[str] = None) -> List[AdaptationRule]
    def store_hitl_review(self, review: HITLReview) -> str
    def get_hitl_reviews(self, status: Optional[str] = None) -> List[HITLReview]
    def store_hotl_supervision(self, supervision: HOTLSupervision) -> str
    def store_decision_policy(self, policy: DecisionPolicy) -> str
    def get_escalation_rules(self, severity: Optional[str] = None) -> List[EscalationRule]
    def store_ethical_control(self, control: EthicalControl) -> str
Models: ContextModel, AdaptationRule, MonitoringRule, EvaluationFramework, AccountabilityRecord, HITLReview, HOTLSupervision, DecisionPolicy, EscalationRule, EthicalControl, DecisionConstraint.

7. Events
All repository events inherit from RepositoryEvent.

RepositoryEvent
python
Copy
Download
@dataclass
class RepositoryEvent:
    repository_name: str
    entity_id: str
    event_type: str  # created, updated, deleted, validated, queried, etc.
    timestamp: datetime
    payload: Optional[Dict[str, Any]] = None
Specific Event Types
RawDocumentCreated, RawDocumentDeleted

EvidenceStored, EvidenceValidated

ConceptStored, KnowledgeUpdated

PredictionGenerated, ScenarioCreated

DecisionApproved, DecisionRejected

EvaluationCompleted, LessonRecorded

AdaptationEventLogged, FeedbackReceived

ModelRegistered, ModelUpdated

All events are published to the kernel's EventBus.

8. Exceptions
Exception	Description
RepositoryError	Base exception for all repository errors
EntityNotFoundError	Entity not found by ID
DuplicateEntityError	Entity already exists
ValidationError	Input validation failed
StorageError	Underlying storage operation failed
SearchError	Search operation failed
9. Usage Example
python
Copy
Download
from repository import RepositoryRegistry, RepositoryFactory
from repository.raw_repository import RawDocument, SourceType, FileFormat
from repository.evidence_repository import EvidenceObject, EvidenceClaim
from repository.knowledge_repository import Concept

# Create repositories
factory = RepositoryFactory(storage_provider, event_bus)
raw_repo = factory.create_raw_repository()
ev_repo = factory.create_evidence_repository()
kn_repo = factory.create_knowledge_repository()

RepositoryRegistry.register("raw", raw_repo)
RepositoryRegistry.register("evidence", ev_repo)
RepositoryRegistry.register("knowledge", kn_repo)

# 1. Ingest a document
doc_id = raw_repo.ingest_document(
    data=b"PDF content...",
    filename="climate_strategy.pdf",
    source_type=SourceType.DOCUMENT,
    file_format=FileFormat.PDF,
    metadata={"sector": "climate", "jurisdiction": "Kenya"},
    tags=["adaptation", "policy"]
)

# 2. Extract and store evidence
claim = EvidenceClaim(
    claim="Rainfall variability affects maize productivity",
    confidence=0.87,
    source_id=doc_id,
    source_type="document"
)
evidence = EvidenceObject(
    title="Maize and Rainfall Variability",
    claims=[claim],
    source="Climate Dataset",
    domain="agriculture"
)
ev_id = ev_repo.store_evidence(evidence)

# 3. Validate evidence
ev_repo.validate_evidence(ev_id, validator="climate_expert")

# 4. Create knowledge
concept = Concept(
    name="Rainfall Variability",
    description="Variation in rainfall patterns over time",
    related_concepts=["Maize", "Drought", "Adaptation"]
)
kn_repo.store_concept(concept)

# 5. Search
results = raw_repo.search_documents({"sector": "climate"})
10. Related Documents
README.md – Overview and quick start

ARCHITECTURE.md – System architecture

DESIGN.md – Design decisions and patterns

EXECUTION_FLOW.md – End‑to‑end flow

EXTENSION_GUIDE.md – How to add new repositories or sectors

text
Copy
Download

---

This completes the API reference. With `ARCHITECTURE.md`, `DESIGN.md`, and `API.md` now frozen, the repository layer is fully specified. 
