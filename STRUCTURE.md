CAMEAL/
│
├── kernel/                              # Runtime foundation
│   ├── lifecycle/
│   ├── container/
│   ├── events/
│   ├── orchestration/
│   ├── managers/
│   ├── providers/
│   ├── scheduler/
│   └── runtime/
│
├── foundation/                          # Shared primitives/contracts
│   ├── schemas/
│   ├── interfaces/
│   ├── configuration/
│   ├── exceptions/
│   ├── constants/
│   └── utilities/
│
├── security/                            # Trust & protection layer
│   │
│   ├── services/
│   │   ├── authentication/
│   │   ├── authorization/
│   │   ├── identity/
│   │   ├── access_control/
│   │   ├── privacy/
│   │   ├── cryptography/
│   │   ├── integrity/
│   │   ├── trust/
│   │   ├── risk/
│   │   ├── audit/
│   │   └── ai_security/
│   │
│   ├── stores/
│   │   ├── identity_store/
│   │   ├── credential_store/
│   │   ├── key_store/
│   │   ├── policy_store/
│   │   ├── trust_store/
│   │   └── audit_store/
│   │
│   ├── policies/
│   ├── contracts/
│   └── providers/
│
├── context/                             # Context Registry + Engine
│   │
│   ├── registry/
│   │   ├── spatial.yaml
│   │   ├── temporal.yaml
│   │   ├── jurisdictional.yaml
│   │   ├── institutional.yaml
│   │   ├── operational.yaml
│   │   └── environmental.yaml
│   │
│   ├── engine/
│   │   ├── resolver.py
│   │   ├── enrichment.py
│   │   ├── inference.py
│   │   └── conflict_resolution.py
│   │
│   ├── ontology/
│   ├── validators/
│   ├── provenance/
│   └── versioning/
│
├── repository/                          # CAMEAL memory layer
│
│   ├── source_repository/               # External origins
│   │   ├── catalogs/
│   │   ├── connectors/
│   │   ├── metadata/
│   │   └── provenance/
│   │
│   ├── asset_repository/                # Raw assets
│   │   ├── raw/
│   │   ├── validated/
│   │   ├── quarantined/
│   │   ├── processed/
│   │   └── archive/
│   │
│   ├── evidence_repository/             # Verified evidence
│   │   ├── evidence_objects/
│   │   ├── validation/
│   │   ├── scoring/
│   │   └── provenance/
│   │
│   ├── knowledge_repository/             # Structured knowledge
│   │   ├── ontology/
│   │   ├── entities/
│   │   ├── relationships/
│   │   ├── graph/
│   │   ├── rules/
│   │   └── versions/
│   │
│   ├── vector_repository/               # Semantic retrieval
│   │   ├── embeddings/
│   │   ├── indexes/
│   │   ├── collections/
│   │   └── snapshots/
│   │
│   └── model_repository/
│       ├── models/
│       ├── checkpoints/
│       ├── prompts/
│       └── evaluations/
│
├── services/                            # Shared capabilities
│   ├── ingestion_service/
│   ├── extraction_service/
│   ├── context_service/
│   ├── evidence_service/
│   ├── knowledge_service/
│   ├── retrieval_service/
│   ├── model_service/
│   ├── provenance_service/
│   ├── workflow_service/
│   ├── scheduler_service/
│   ├── notification_service/
│   └── observability_service/
│
├── intelligence/                        # Cognitive layer
│
│   ├── perception/
│   │   ├── document_understanding/
│   │   ├── entity_extraction/
│   │   └── pattern_detection/
│   │
│   ├── reasoning/
│   │   ├── inference_engine/
│   │   ├── rule_engine/
│   │   ├── causal_reasoning/
│   │   └── explanation_engine/
│   │
│   ├── synthesis/
│   │   ├── evidence_synthesis/
│   │   ├── knowledge_fusion/
│   │   └── contradiction_resolution/
│   │
│   ├── prediction/
│   │   ├── forecasting/
│   │   ├── simulation/
│   │   └── risk_prediction/
│   │
│   ├── decision_intelligence/
│   │   ├── recommendations/
│   │   ├── options/
│   │   ├── tradeoffs/
│   │   └── decision_briefs/
│   │
│   ├── agents/
│   │   ├── research_agent/
│   │   ├── analyst_agent/
│   │   ├── drafting_agent/
│   │   └── monitoring_agent/
│   │
│   ├── llm/
│   └── ml/
│
├── query/                               # Human/Agent interaction layer
│   │
│   ├── intake/
│   ├── intent/
│   ├── planners/
│   ├── context/
│   ├── retrieval/
│   ├── analysis/
│   ├── decision_support/
│   ├── research/
│   ├── drafting/
│   ├── reasoning/
│   └── response/
│
├── cameal/                              # CAMEAL adaptive intelligence loop
│
│   ├── monitoring/
│   │   ├── indicators/
│   │   ├── signals/
│   │   └── alerts/
│   │
│   ├── evaluation/
│   │   ├── metrics/
│   │   ├── benchmarks/
│   │   └── impact/
│   │
│   ├── accountability/
│   │   ├── actors/
│   │   ├── decisions/
│   │   └── responsibility/
│   │
│   ├── learning/
│   │   ├── feedback/
│   │   ├── patterns/
│   │   └── model_updates/
│   │
│   ├── adaptation/
│   │   ├── recommendations/
│   │   ├── interventions/
│   │   └── adaptation_plans/
│   │
│   └── orchestrator.py
│
├── cameal_os/                           # Operational execution system
│
│   ├── edge/
│   │   ├── connectors/
│   │   ├── api_gateway/
│   │   ├── security_gateway/
│   │   └── quarantine/
│   │
│   ├── ingestion/
│   ├── extraction/
│   ├── preprocessing/
│   ├── normalization/
│   ├── chunking/
│   ├── classification/
│   ├── indexing/
│   ├── execution/
│   ├── monitoring/
│   └── observability/
│
├── human_control/                       # Human authority layer
│
│   ├── HITL/
│   │   ├── review_queue/
│   │   ├── approvals/
│   │   ├── adjudication/
│   │   ├── consent/
│   │   └── overrides/
│   │
│   ├── HOTL/
│   │   ├── supervision/
│   │   ├── dashboards/
│   │   ├── drift_monitoring/
│   │   └── alerts/
│   │
│   └── escalation/
│       ├── engine/
│       ├── triggers/
│       ├── workflows/
│       ├── queues/
│       ├── assignments/
│       └── records/
│
├── governance/                          # Constitutional layer
│   ├── constitution/
│   ├── policies/
│   ├── compliance/
│   ├── audits/
│   ├── approvals/
│   ├── migration/
│   └── rollback/
│
├── reports/                             # Knowledge products
│   ├── generators/
│   ├── templates/
│   ├── validation/
│   ├── provenance/
│   └── archive/
│
├── outputs/                             # Delivery layer
│   ├── documents/
│   ├── dashboards/
│   ├── visualizations/
│   ├── api/
│   ├── exports/
│   └── notifications/
│
├── domains/
│   ├── agriculture/
│   ├── climate/
│   ├── health/
│   ├── finance/
│   └── governance/
│
├── analytics/
│   ├── descriptive/
│   ├── diagnostic/
│   ├── predictive/
│   ├── prescriptive/
│   └── early_warning/
│
├── interfaces/
│   ├── api/
│   ├── cli/
│   ├── dashboard/
│   └── integrations/
│
├── tests/
├── docs/
├── scripts/
├── config/
├── docker/
│
├── README.md
├── ARCHITECTURE.md
├── SECURITY.md
└── pyproject.toml
