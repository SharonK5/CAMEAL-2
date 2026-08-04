ingestion/
│
├── api/                         # External entry points
│   ├── ingestion_api.py
│   └── request_models.py
│
├── operations/                  # Business capabilities
│   ├── ingest_file.py
│   ├── ingest_directory.py
│   ├── ingest_dataset.py
│   ├── ingest_stream.py
│   └── register_artifact.py
│
├── workflows/                   # Process orchestration
│   ├── document_ingestion.py
│   ├── batch_ingestion.py
│   ├── evidence_ingestion.py
│   └── adaptive_ingestion.py
│
├── stages/                      # Atomic processing units
│   ├── acquisition.py
│   ├── authentication.py
│   ├── format_detection.py
│   ├── extraction.py
│   ├── ocr.py
│   ├── parsing.py
│   ├── cleaning.py
│   ├── normalization.py
│   ├── metadata_extraction.py
│   ├── chunking.py
│   ├── embedding.py
│   ├── evidence_mapping.py
│   ├── validation.py
│   ├── provenance_capture.py
│   └── storage.py
│
├── registry/                    # Discovery and resolution
│   ├── stage_registry.py
│   ├── operation_registry.py
│   ├── workflow_registry.py
│   ├── parser_registry.py
│   ├── provider_registry.py
│   └── policy_registry.py
│
├── policies/                    # Declarative rules
│   ├── ingestion.yaml
│   ├── security.yaml
│   ├── deduplication.yaml
│   ├── ocr.yaml
│   ├── chunking.yaml
│   ├── storage.yaml
│   └── provenance.yaml
│
├── models/                      # Domain objects
│   ├── document.py
│   ├── document_profile.py
│   ├── artifact.py
│   ├── chunk.py
│   ├── evidence.py
│   ├── provenance.py
│   ├── lineage.py
│   ├── ingestion_request.py
│   └── ingestion_result.py
│
├── services/                    # Reusable domain logic
│   ├── document_service.py
│   ├── artifact_service.py
│   ├── evidence_service.py
│   └── provenance_service.py
│
├── intelligence/                # Adaptive decisions
│   ├── chunking_decision_engine.py
│   ├── extraction_decision_engine.py
│   ├── quality_engine.py
│   └── routing_engine.py
│
├── validators/
│   ├── schema_validator.py
│   ├── quality_validator.py
│   ├── integrity_validator.py
│   └── provenance_validator.py
│
├── providers/                   # Implementations
│   ├── parsers/
│   ├── storage/
│   ├── embeddings/
│   └── OCR/
│
├── adapters/                    # External systems
│   ├── filesystem.py
│   ├── s3.py
│   ├── database.py
│   └── api.py
│
├── runtime/                     # Execution engine
│   ├── pipeline_engine.py
│   ├── execution_context.py
│   └── bootstrap.py
│
├── events/
│   ├── ingestion_started.py
│   ├── artifact_created.py
│   └── ingestion_completed.py
│
├── metrics/
│   ├── ingestion_metrics.py
│   └── quality_metrics.py
│
├── contracts/
│   ├── parser_contract.py
│   ├── storage_contract.py
│   └── stage_contract.py
│
├── exceptions/
│
└── tests/
