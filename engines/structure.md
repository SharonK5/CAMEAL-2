engines/
│
├── __init__.py
│
├── dynamic_execution_engine.py     # Runtime orchestrator
├── execution_context.py            # Runtime context shared across stages
├── execution_plan.py               # Compiled execution DAG/plan
├── execution_result.py             # Final execution outcome
├── execution_state.py              # Execution lifecycle/state machine
│
├── dispatcher.py                   # Executes stages from a plan
├── pipeline_builder.py             # Compiles Workflow → ExecutionPlan
├── dependency_resolver.py          # Resolves stage dependencies
├── operation_resolver.py           # OperationDescriptor → Workflow
├── transaction_manager.py          # Transaction boundaries
├── event_dispatcher.py             # Runtime events
├── exceptions.py                   # Engine exceptions
│
├── registries/
│   ├── __init__.py
│   ├── registry_manager.py
│   ├── operation_registry.py
│   ├── stage_registry.py
│   └── plugin_registry.py
│
├── operations/
│   ├── __init__.py
│   ├── operation_descriptor.py
│   ├── operation_metadata.py
│   ├── base_operation.py           # Optional
│   ├── construct_context.py
│   ├── infer_context.py
│   ├── govern_context.py
│   ├── validate_context.py
│   ├── explain_context.py
│   ├── assess_context.py
│   └── learn_context.py
│
├── workflows/
│   ├── loader.py
│   ├── validator.py
│   ├── workflow_registry.py
│   └── definitions/
│       ├── construct_context.yaml
│       ├── infer_context.yaml
│       ├── govern_context.yaml
│       ├── validate_context.yaml
│       ├── explain_context.yaml
│       ├── assess_context.yaml
│       └── learn_context.yaml
│
├── stages/
│   ├── base_stage.py
│   ├── stage_context.py
│   ├── stage_result.py
│   ├── construction/
│   ├── reasoning/
│   ├── governance/
│   ├── confidence/
│   ├── explanation/
│   ├── learning/
│   └── system/
│
└── plugins/
    ├── loader.py
    └── plugin_manager.py
