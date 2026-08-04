context/
│
├── __init__.py
├── version.py
│
├── models/                                  # Immutable data contracts
│   ├── __init__.py
│   ├── context.py                           # GovernanceContext
│   ├── evidence.py                          # Evidence object
│   ├── assessment.py                        # Assessment model
│   ├── confidence.py                        # Confidence result
│   ├── metadata.py                          # Identity/version metadata
│   ├── provenance.py                        # Source lineage
│   ├── decision.py                          # Decision contract
│   ├── lifecycle.py                         # State model
│   ├── factory.py                           # Object creation invariants
│   ├── builders.py                          # Controlled construction
│   └── serializers.py                       # Serialization contracts
│
│
├── evidence/                               # Evidence governance layer
│   │
│   ├── evidence_registry.py
│   ├── evidence_validator.py
│   ├── evidence_quality.py
│   ├── evidence_lineage.py
│   ├── evidence_classifier.py
│   └── evidence_store.py
│
│
├── construction/                            # Context construction pipeline
│   │
│   ├── construction_engine.py               # Orchestrator only
│   ├── pipeline.py                           # Execution graph
│   │
│   ├── stages/
│   │   ├── normalization.py
│   │   ├── resolver.py
│   │   ├── ontology_enrichment.py
│   │   ├── inference.py
│   │   ├── validation.py
│   │   ├── provenance.py
│   │   ├── metadata.py
│   │   └── explanation.py
│   │
│   └── validators/
│       ├── schema_validator.py
│       ├── consistency_validator.py
│       └── completeness_validator.py
│
│
├── normalization/                           # Context standardisation
│   │
│   ├── pipeline.py
│   ├── registry.py
│   ├── base.py
│   │
│   ├── dimensions/
│   │   ├── spatial.py
│   │   ├── temporal.py
│   │   ├── jurisdictional.py
│   │   ├── institutional.py
│   │   └── operational.py
│   │
│   └── rules/
│       ├── spatial.yaml
│       ├── temporal.yaml
│       ├── jurisdictional.yaml
│       ├── institutional.yaml
│       └── operational.yaml
│
│
├── knowledge/                               # Externalised knowledge layer
│   │
│   ├── ontology/
│   │   ├── ontology_registry.py
│   │   ├── loader.py
│   │   └── validator.py
│   │
│   ├── rules/
│   │   ├── rule_registry.py
│   │   └── loader.py
│   │
│   ├── mappings/
│   │   └── mappings.yaml
│   │
│   ├── schemas/
│   │   └── schemas.yaml
│   │
│   └── risk/
│       ├── risk_registry.py
│       ├── categories.yaml
│       ├── thresholds.yaml
│       └── scoring_rules.yaml
│
│
├── inference/                               # Reasoning subsystem
│   │
│   ├── inference_manager.py
│   ├── inference_registry.py
│   ├── base.py
│   │
│   ├── deterministic/
│   │   ├── symbolic.py
│   │   ├── ontology.py
│   │   ├── graph.py
│   │   └── rules/
│   │       └── inference_rules.yaml
│   │
│   ├── probabilistic/
│   │   └── ml.py
│   │
│   └── generative/
│       └── llm.py
│
│
├── confidence/                              # Confidence and uncertainty layer
│   │
│   ├── confidence_aggregator.py
│   ├── scorer_registry.py
│   ├── base_scorer.py
│   │
│   ├── scorers/
│   │   ├── spatial.py
│   │   ├── temporal.py
│   │   ├── jurisdictional.py
│   │   ├── institutional.py
│   │   ├── operational.py
│   │   ├── ml.py
│   │   └── llm.py
│   │
│   └── policies/
│       └── confidence.yaml
│
│
├── governance/                              # Constitutional governance kernel
│   │
│   ├── governance_engine.py
│   ├── decision_engine.py
│   │
│   ├── constitution/                         # Immutable principles
│   │   ├── principles.yaml
│   │   ├── constraints.yaml
│   │   ├── rights.yaml
│   │   └── enforcement.py
│   │
│   ├── enforcement/
│   │   ├── constitutional_enforcer.py
│   │   ├── policy_enforcer.py
│   │   └── compliance_enforcer.py
│   │
│   ├── policies/                             # External policies
│   │   ├── default.yaml
│   │   ├── confidence.yaml
│   │   ├── approval.yaml
│   │   ├── voting.yaml
│   │   ├── risk.yaml
│   │   ├── severity.yaml
│   │   ├── exposure.yaml
│   │   ├── review.yaml
│   │   ├── security.yaml
│   │   ├── lifecycle.yaml
│   │   └── change_control.yaml
│   │
│   ├── services/
│   │   ├── policy_service.py
│   │   ├── approval_service.py
│   │   ├── voting_service.py
│   │   ├── risk_service.py
│   │   ├── severity_service.py
│   │   └── exposure_service.py
│   │
│   ├── policy_management/
│   │   ├── policy_validator.py
│   │   ├── policy_registry.py
│   │   ├── policy_change_manager.py
│   │   └── policy_integrity.py
│   │
│   ├── hitl/
│   │   ├── review_queue.py
│   │   ├── reviewer_assignment.py
│   │   ├── adjudication.py
│   │   └── escalation.py
│   │
│   ├── hotl/
│   │   ├── executive_review.py
│   │   ├── constitutional_vote.py
│   │   ├── override_manager.py
│   │   └── emergency_override.py
│   │
│   ├── ai_governance/
│   │   ├── model_approval.py
│   │   ├── model_risk_assessment.py
│   │   ├── model_release_gate.py
│   │   └── model_usage_policy.py
│   │
│   ├── models/
│   │   ├── governance_decision.py
│   │   ├── approval.py
│   │   ├── vote.py
│   │   ├── review_task.py
│   │   └── policy_change.py
│   │
│   └── exceptions.py
│
│
├── ai/                                      # AI lifecycle management
│   │
│   └── model_registry/
│       │
│       ├── registry.py
│       ├── loader.py
│       ├── validator.py
│       ├── monitor.py
│       ├── lineage.py
│       ├── version.py
│       │
│       ├── evaluation/
│       │   ├── benchmark.py
│       │   ├── drift.py
│       │   ├── fairness.py
│       │   ├── robustness.py
│       │   └── performance.py
│       │
│       ├── providers/
│       │   ├── sklearn.py
│       │   ├── tensorflow.py
│       │   ├── pytorch.py
│       │   ├── ollama.py
│       │   └── huggingface.py
│       │
│       └── configs/
│           └── models.yaml
│
│
├── explanation/                             # Explainability subsystem
│   │
│   ├── explanation_engine.py
│   ├── builders/
│   ├── templates/
│   └── policies/
│
│
├── lifecycle/
│   │
│   ├── lifecycle_engine.py
│   ├── states.py
│   ├── transitions.py
│   └── guards.py
│
│
├── learning/
│   │
│   ├── feedback_engine.py
│   ├── adaptation_engine.py
│   ├── confidence_calibrator.py
│   ├── policy_recommendation_engine.py
│   └── learning_registry.py
│
│
├── monitoring/
│   │
│   ├── health_monitor.py
│   ├── performance_monitor.py
│   ├── drift_monitor.py
│   ├── governance_monitor.py
│   └── alerting.py
│
│
├── registries/
│   │
│   ├── registry_manager.py
│   ├── context_registry.py
│   ├── knowledge_registry.py
│   ├── governance_registry.py
│   ├── plugin_registry.py
│   └── event_registry.py
│
│
├── events/
│   │
│   ├── event_bus.py
│   ├── event_types.py
│   └── handlers.py
│
│
├── plugins/
│   │
│   ├── loader.py
│   ├── interface.py
│   └── manifests/
│
│
├── security/
│   │
│   ├── authentication.py
│   ├── authorization.py
│   ├── access_control.py
│   ├── encryption.py
│   ├── signature.py
│   ├── integrity.py
│   └── provenance_security.py
│
│
├── audit/
│   │
│   ├── audit_engine.py
│   ├── audit_store.py
│   ├── immutable_log.py
│   ├── compliance.py
│   └── retention.py
│
│
├── infrastructure/
│   │
│   ├── dependency_injection.py
│   ├── configuration.py
│   ├── repository.py
│   ├── cache.py
│   ├── logging.py
│   └── telemetry.py
│
│
├── runtime/
│   │
│   ├── kernel.py
│   ├── bootstrap.py
│   ├── execution_context.py
│   └── health.py
│
│
└── tests/
    │
    ├── models/
    ├── evidence/
    ├── construction/
    ├── normalization/
    ├── knowledge/
    ├── inference/
    ├── confidence/
    ├── governance/
    ├── explanation/
    ├── lifecycle/
    ├── ai/
    ├── monitoring/
    ├── security/
    ├── audit/
    ├── events/
    └── integration/
