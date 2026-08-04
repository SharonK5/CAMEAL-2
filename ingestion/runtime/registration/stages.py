from ingestion.stages import (
    AcquisitionStage,
    AuthenticationStage,
    FormatDetectionStage,
    IntegrityCheckStage,
    ChecksumStage,
    DuplicateDetectionStage,
    ExtractionStage,
    OCRStage,
    ParsingStage,
    CleaningStage,
    NormalizationStage,
    MetadataExtractionStage,
    ChunkingStage,
    EmbeddingStage,
    EvidenceMappingStage,
    ValidationStage,
    QualityAssessmentStage,
    ProvenanceCaptureStage,
    StorageStage,
)



def register_stages(stage_registry):

    stages = {

        "acquisition":
            AcquisitionStage,

        "authentication":
            AuthenticationStage,

        "format_detection":
            FormatDetectionStage,

        "integrity_check":
            IntegrityCheckStage,

        "checksum":
            ChecksumStage,

        "duplicate_detection":
            DuplicateDetectionStage,

        "extraction":
            ExtractionStage,

        "ocr":
            OCRStage,

        "parsing":
            ParsingStage,

        "cleaning":
            CleaningStage,

        "normalization":
            NormalizationStage,

        "metadata_extraction":
            MetadataExtractionStage,

        "chunking":
            ChunkingStage,

        "embedding":
            EmbeddingStage,

        "evidence_mapping":
            EvidenceMappingStage,

        "validation":
            ValidationStage,

        "quality_assessment":
            QualityAssessmentStage,

        "provenance_capture":
            ProvenanceCaptureStage,

        "storage":
            StorageStage,
    }


    for name, stage in stages.items():

        stage_registry.register(
            name,
            stage,
            replace=True,
        )
