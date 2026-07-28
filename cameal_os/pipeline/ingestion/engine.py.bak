import sys
from pathlib import Path
from uuid import uuid4
from datetime import datetime, timezone
import shutil
import hashlib

# Add knowledge path for constitution engine
sys.path.append(str(Path(__file__).parent.parent.parent / "knowledge"))
from enforcement_engine import ConstitutionEnforcementEngine

from context.resolver import ContextResolver
from context.validator import ContextValidator
from governance.enforcer import GovernanceEnforcer
from evidence.classifier import EvidenceClassifier
from evidence.quality import EvidenceQualityScorer
from evidence.identity import generate_evidence_id
from provenance.tracker import ProvenanceTracker


class IngestionEngine:
    """
    CAMEAL Ingestion Engine – fully constitutional, context‑aware,
    and evidence‑driven.
    """

    def __init__(self):
        self.root = Path(__file__).parent.parent.parent
        self.sources_dir = self.root / "knowledge" / "evidence" / "sources"
        self.metadata_dir = self.sources_dir / "metadata"
        self.sources_dir.mkdir(parents=True, exist_ok=True)
        self.metadata_dir.mkdir(parents=True, exist_ok=True)

        # CAMEAL layers
        self.context_resolver = ContextResolver()
        self.context_validator = ContextValidator()
        self.governance_enforcer = GovernanceEnforcer()

        # Evidence classifier with dynamic taxonomy & governance
        self.evidence_classifier = EvidenceClassifier(
            root_dir=self.root,
            constitution_engine=self.governance_enforcer.enforcer
        )

        self.quality_scorer = EvidenceQualityScorer()
        self.provenance_tracker = ProvenanceTracker(self.metadata_dir)

    def ingest(
        self,
        file_path: Path,
        source_type: str = "",
        description: str = "",
        provided_context: dict = None,
        file_metadata: dict = None
    ) -> dict:
        """
        Ingest a file into the CAMEAL OS.

        Flow:
        1. Resolve context from file, metadata, and user input.
        2. Validate context against the constitution.
        3. Enforce governance (constitutional rules).
        4. Classify evidence (dynamic taxonomy + ML fallback).
        5. Score quality and reliability.
        6. Store the file with provenance.
        7. Validate governance status (quarantine if needed).
        """
        execution_id = str(uuid4())
        file_path = Path(file_path).resolve()
        if not file_path.exists():
            return {
                "status": "ERROR",
                "execution_id": execution_id,
                "message": f"File not found: {file_path}"
            }

        # 1. Context Resolution (auto‑extract)
        context = self.context_resolver.resolve(
            provided=provided_context or {},
            file_path=file_path,
            file_metadata=file_metadata or {}
        )

        # 2. Context Validation (constitutional)
        violations = self.context_validator.validate(context)
        if violations:
            return {
                "status": "REJECTED",
                "execution_id": execution_id,
                "violations": violations,
                "message": "Context violates constitutional requirements."
            }

        # 3. Governance Enforcement
        if not self.governance_enforcer.validate(context):
            return {
                "status": "REJECTED",
                "execution_id": execution_id,
                "message": "Governance check failed (context not approved)."
            }

        # 4. Evidence Classification
        content_preview = self._get_content_preview(file_path)
        classification_result = self.evidence_classifier.classify(
            file_path=file_path,
            source_type=source_type,
            metadata=file_metadata,
            content=content_preview,
            provenance={"ingestion_id": execution_id},
            context=context
        )

        # 5. Quality Scoring (can refine based on classification)
        quality_score = self.quality_scorer.score(
            file_path, context, classification_result
        )

        # 6. Storage & Provenance
        evidence_id = classification_result.evidence_id
        file_hash = self._compute_hash(file_path)
        timestamp = datetime.now(timezone.utc).isoformat()

        dest_filename = f"{evidence_id}{file_path.suffix}"
        dest_path = self.sources_dir / dest_filename
        shutil.copy2(file_path, dest_path)

        self.provenance_tracker.record(
            evidence_id,
            dest_path,
            context,
            classification_result.category,
            classification_result.quality_score,
            file_path.name,
            file_hash,
            timestamp,
            classification_result=classification_result.to_dict()
        )

        # 7. Governance Status Check
        if classification_result.governance_status == "QUARANTINED":
            return {
                "status": "REJECTED",
                "execution_id": execution_id,
                "evidence_id": evidence_id,
                "message": "Evidence quarantined due to governance violations.",
                "constitutional_checks": classification_result.constitutional_checks,
                "classification": classification_result.category,
                "confidence": classification_result.confidence,
                "storage_path": str(dest_path)
            }

        # 8. Success
        return {
            "status": "SUCCESS",
            "execution_id": execution_id,
            "evidence_id": evidence_id,
            "classification": classification_result.category,
            "subtype": classification_result.subtype,
            "confidence": classification_result.confidence,
            "quality_score": classification_result.quality_score,
            "reliability_score": classification_result.reliability_score,
            "governance_status": classification_result.governance_status,
            "requires_human_review": classification_result.requires_human_review,
            "constitutional_checks": classification_result.constitutional_checks,
            "storage_path": str(dest_path),
            "metadata_path": str(self.metadata_dir / f"{evidence_id}.metadata.yaml"),
            "message": "Ingestion complete. Ready for preprocessing."
        }

    def _get_content_preview(self, file_path: Path, limit: int = 5000) -> str:
        """Extract a text preview from the file for classification."""
        ext = file_path.suffix.lower()
        if ext in ['.txt', '.csv', '.json', '.md', '.rst', '.xml', '.html']:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    return f.read(limit)
            except UnicodeDecodeError:
                # fallback to latin‑1
                try:
                    with open(file_path, 'r', encoding='latin-1') as f:
                        return f.read(limit)
                except:
                    pass
        return ""

    def _compute_hash(self, file_path: Path) -> str:
        """Compute SHA‑256 hash of the file for provenance."""
        hasher = hashlib.sha256()
        with open(file_path, 'rb') as f:
            for chunk in iter(lambda: f.read(65536), b''):
                hasher.update(chunk)
        return hasher.hexdigest()


# --- CLI Test ---
if __name__ == "__main__":
    engine = IngestionEngine()

    # Create a dummy file
    dummy = Path("/tmp/test_policy.txt")
    dummy.write_text("This is a draft climate resilience policy for Kakamega County.")

    print("--- TEST: Ingest with full context ---")
    result = engine.ingest(
        file_path=dummy,
        source_type="policy_document",
        description="Draft policy",
        provided_context={
            "spatial": "Kakamega County",
            "temporal": "2026",
            "jurisdictional": "NDMA",
            "institutional": "TSM Consultants",
            "operational": "normal"
        },
        file_metadata={"author": "Sharon Kaitano"}
    )

    print(result)
    dummy.unlink()
