context/
│
├── config/
│   ├── system.yaml                         # Runtime configuration
│   ├── environment.yaml                    # Deployment environment
│   └── features.yaml                       # Enabled capabilities
│
│
├── knowledge/
│   │
│   ├── ontology/                           # Domain concepts
│   │   ├── dimensions.yaml
│   │   ├── entities.yaml
│   │   ├── relationships.yaml
│   │   ├── classifications.yaml
│   │   └── vocabularies.yaml
│   │
│   ├── schemas/                            # Data contracts
│   │   ├── context.yaml
│   │   ├── evidence.yaml
│   │   ├── assessment.yaml
│   │   ├── confidence.yaml
│   │   └── decision.yaml
│   │
│   ├── rules/                              # Reasoning rules
│   │   ├── inference.yaml
│   │   ├── validation.yaml
│   │   ├── normalization.yaml
│   │   ├── conflict_resolution.yaml
│   │   └── adaptation.yaml
│   │
│   ├── mappings/                           # Canonical mappings
│   │   ├── spatial.yaml
│   │   ├── jurisdictional.yaml
│   │   ├── institutional.yaml
│   │   ├── sector.yaml
│   │   └── terminology.yaml
│   │
│   ├── risk/                               # Risk knowledge
│   │   ├── categories.yaml
│   │   ├── thresholds.yaml
│   │   ├── scoring.yaml
│   │   └── mitigation.yaml
│   │
│   └── parameters/                         # System parameters
│       ├── confidence.yaml
│       ├── quality.yaml
│       ├── evidence.yaml
│       ├── lifecycle.yaml
│       └── defaults.yaml
│
│
├── governance/
│   │
│   ├── constitution/                       # Immutable governance layer
│   │   ├── principles.yaml
│   │   ├── constraints.yaml
│   │   ├── rights.yaml
│   │   └── obligations.yaml
│   │
│   ├── policies/                           # Operational governance rules
│   │   ├── approval.yaml
│   │   ├── confidence.yaml
│   │   ├── voting.yaml
│   │   ├── review.yaml
│   │   ├── escalation.yaml
│   │   ├── risk.yaml
│   │   ├── severity.yaml
│   │   ├── exposure.yaml
│   │   ├── security.yaml
│   │   ├── lifecycle.yaml
│   │   └── change_control.yaml
│   │
│   └── ai_governance/
│       ├── model_approval.yaml
│       ├── model_risk.yaml
│       ├── model_release.yaml
│       └── model_usage.yaml
│
│
├── normalization/
│   │
│   ├── spatial.yaml
│   ├── temporal.yaml
│   ├── jurisdictional.yaml
│   ├── institutional.yaml
│   └── operational.yaml
│
│
├── inference/
│   │
│   ├── symbolic_rules.yaml
│   ├── ontology_rules.yaml
│   ├── graph_rules.yaml
│   ├── ml_parameters.yaml
│   └── llm_policies.yaml
│
│
├── confidence/
│   │
│   ├── scoring.yaml
│   ├── weights.yaml
│   ├── thresholds.yaml
│   └── escalation.yaml
│
│
├── lifecycle/
│   │
│   ├── states.yaml
│   ├── transitions.yaml
│   └── guards.yaml
│
│
├── evidence/
│   │
│   ├── source_types.yaml
│   ├── quality_rules.yaml
│   ├── classification.yaml
│   └── provenance_rules.yaml
│
│
├── ai/
│   │
│   ├── models.yaml
│   ├── providers.yaml
│   ├── evaluation.yaml
│   ├── monitoring.yaml
│   └── release_gates.yaml
│
│
├── security/
│   │
│   ├── roles.yaml
│   ├── permissions.yaml
│   ├── access_policies.yaml
│   └── encryption.yaml
│
│
├── audit/
│   │
│   ├── events.yaml
│   ├── retention.yaml
│   ├── compliance.yaml
│   └── reporting.yaml
│
│
└── plugins/
    │
    ├── registry.yaml
    ├── capabilities.yaml
    └── manifests/
