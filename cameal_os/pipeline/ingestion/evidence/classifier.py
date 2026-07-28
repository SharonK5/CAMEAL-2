import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from uuid import uuid4
import yaml

import magic
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import pickle

# =============================================================================
# DYNAMIC LOADERS (from constitution)
# =============================================================================

class TaxonomyLoader:
    """Loads evidence taxonomy from constitution/evidence/taxonomy.yaml."""
    def __init__(self, taxonomy_path: Path):
        self.taxonomy_path = taxonomy_path
        self.categories = []
        self.subtypes = {}
        self._load()

    def _load(self):
        with open(self.taxonomy_path, 'r') as f:
            data = yaml.safe_load(f)
        self.categories = data.get('categories', [])
        self.subtypes = data.get('subtypes', {})

    def get_subtypes(self, category: str) -> list:
        return self.subtypes.get(category, [])

    def get_all_categories(self) -> list:
        return self.categories

    def is_valid_category(self, category: str) -> bool:
        return category in self.categories

    def is_valid_subtype(self, category: str, subtype: str) -> bool:
        return subtype in self.subtypes.get(category, [])

class GovernanceLoader:
    """Loads evidence governance from constitution/governance/evidence_governance.yaml."""
    def __init__(self, governance_path: Path):
        self.governance_path = governance_path
        self.data = {}
        self._load()

    def _load(self):
        with open(self.governance_path, 'r') as f:
            self.data = yaml.safe_load(f)

    def get_principles(self) -> List[Dict]:
        return self.data.get('principles', [])

    def get_mandatory_fields(self) -> List[str]:
        return self.data.get('mandatory_fields', [])

    def get_governance_states(self) -> List[str]:
        return self.data.get('governance_states', [])

# =============================================================================
# GOVERNANCE OBJECT (Constitutional Classification)
# =============================================================================

@dataclass
class EvidenceClassification:
    evidence_id: str
    category: str
    subtype: str
    confidence: float
    quality_score: float
    reliability_score: float
    provenance: Dict = field(default_factory=dict)
    context: Dict = field(default_factory=lambda: {
        "spatial": None,
        "temporal": None,
        "jurisdictional": None,
        "institutional": None,
        "operational": None
    })
    governance_status: str = "PENDING"
    classifier: str = "CAMEAL_EvidenceClassifier"
    version: str = "1.0.0"
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    signals: List[Dict] = field(default_factory=list)
    reasoning: List[str] = field(default_factory=list)
    conflicts: List[str] = field(default_factory=list)
    constitutional_checks: List[str] = field(default_factory=list)
    requires_human_review: bool = False

    def to_dict(self):
        return asdict(self)

    def to_yaml(self):
        return yaml.dump(self.to_dict(), default_flow_style=False)

# =============================================================================
# DETECTORS
# =============================================================================

class MimeDetector:
    def __init__(self):
        self.mime = magic.Magic(mime=True)

    def detect(self, file_path: Path) -> Dict:
        mime_type = self.mime.from_file(str(file_path))
        ext = file_path.suffix.lower()
        return {
            "mime_type": mime_type,
            "extension": ext,
            "signal_strength": 0.9 if mime_type else 0.3
        }

class MetadataAnalyzer:
    def analyze(self, source_type: str, file_metadata: Dict) -> Dict:
        signals = []
        confidence = 0.0
        if source_type:
            signals.append({"source_type": source_type})
            confidence += 0.7
        if file_metadata.get('classification_hint'):
            signals.append({"hint": file_metadata['classification_hint']})
            confidence += 0.3
        confidence = min(confidence / 2, 1.0)
        return {
            "signals": signals,
            "confidence": confidence,
            "source_type": source_type
        }

class DocumentStructureAnalyzer:
    def analyze(self, content: str) -> Dict:
        patterns = {
            "has_doi": bool(re.search(r'10\.\d{4,9}/[-._;()/:A-Z0-9]+', content, re.I)),
            "has_abstract": bool(re.search(r'\b(abstract|executive summary)\b', content[:500], re.I)),
            "has_references": bool(re.search(r'\b(references|bibliography|works cited)\b', content[-1000:], re.I)),
            "has_sections": bool(re.search(r'\b(section|article|clause)\s+\d+\b', content, re.I)),
            "has_executive_summary": bool(re.search(r'\bexecutive summary\b', content[:500], re.I)),
            "has_methodology": bool(re.search(r'\b(methodology|methods|approach)\b', content[:1500], re.I)),
            "has_results": bool(re.search(r'\b(results|findings|outcomes)\b', content[:2000], re.I)),
            "has_discussion": bool(re.search(r'\b(discussion|conclusion|implications)\b', content[-1500:], re.I)),
        }
        confidence = sum(1 for v in patterns.values() if v) / len(patterns)
        return {
            "patterns": patterns,
            "confidence": confidence,
            "signals": [k for k, v in patterns.items() if v]
        }

class KeywordScorer:
    def __init__(self):
        self.keywords = {
            "policy": ["policy", "strategy", "plan", "framework", "guideline", "regulation", "act", "gazette", "ordinance", "mandate"],
            "scientific": ["abstract", "methodology", "results", "discussion", "references", "doi", "peer-reviewed", "journal", "hypothesis"],
            "environmental": ["climate", "rainfall", "temperature", "emissions", "biodiversity", "satellite", "ndvi", "hydro", "ecosystem", "conservation"],
            "administrative": ["budget", "expenditure", "procurement", "minutes", "audit", "compliance", "internal", "staffing", "logistics"],
            "survey": ["household", "respondent", "questionnaire", "enumerator", "sampling", "survey", "interview", "population", "sample"]
        }

    def score(self, content: str) -> Dict:
        content_lower = content.lower()
        scores = {}
        signals = []
        for category, words in self.keywords.items():
            count = sum(1 for w in words if w in content_lower)
            scores[category] = count / len(words)
            if count > 0:
                signals.append({category: count})
        best = max(scores, key=scores.get) if scores else None
        max_score = scores[best] if best else 0.0
        return {
            "scores": scores,
            "best_match": best,
            "confidence": max_score,
            "signals": signals
        }

class MLClassifier:
    def __init__(self, model_path: Optional[Path] = None):
        self.vectorizer = TfidfVectorizer(max_features=1000)
        self.model = LogisticRegression(multi_class='multinomial', max_iter=500)
        self.labels = ["policy", "scientific", "environmental", "administrative", "survey"]
        self.is_trained = False
        if model_path and model_path.exists():
            with open(model_path, 'rb') as f:
                self.vectorizer, self.model = pickle.load(f)
                self.is_trained = True

    def predict(self, content: str) -> Dict:
        if not self.is_trained or not content.strip():
            return {"classification": None, "confidence": 0.0}
        X = self.vectorizer.transform([content])
        probs = self.model.predict_proba(X)[0]
        best_idx = probs.argmax()
        label = self.labels[best_idx]
        confidence = probs[best_idx]
        return {
            "classification": label,
            "confidence": confidence,
            "probabilities": dict(zip(self.labels, probs))
        }

# =============================================================================
# MAIN CLASSIFIER (Now Constitutional)
# =============================================================================

class EvidenceClassifier:
    def __init__(
        self,
        root_dir: Path,
        taxonomy_path: Optional[Path] = None,
        governance_path: Optional[Path] = None,
        params_path: Optional[Path] = None,
        ml_model_path: Optional[Path] = None,
        constitution_engine=None
    ):
        self.root_dir = root_dir

        # Load taxonomy
        if taxonomy_path is None:
            taxonomy_path = root_dir / "knowledge" / "constitution" / "evidence" / "taxonomy.yaml"
        self.taxonomy = TaxonomyLoader(taxonomy_path)

        # Load governance
        if governance_path is None:
            governance_path = root_dir / "knowledge" / "constitution" / "governance" / "evidence_governance.yaml"
        self.governance = GovernanceLoader(governance_path)

        # Load classification parameters
        if params_path is None:
            params_path = root_dir / "knowledge" / "constitution" / "parameters" / "thresholds.yaml"
        with open(params_path, 'r') as f:
            params = yaml.safe_load(f)
        self.thresholds = params.get('thresholds', {})
        self.weights = params.get('weights', {})

        self.constitution_engine = constitution_engine

        # Detectors
        self.mime_detector = MimeDetector()
        self.metadata_analyzer = MetadataAnalyzer()
        self.structure_analyzer = DocumentStructureAnalyzer()
        self.keyword_scorer = KeywordScorer()
        self.ml_classifier = MLClassifier(ml_model_path)

    def classify(
        self,
        file_path: Path,
        source_type: str = "",
        metadata: Dict = None,
        content: str = "",
        provenance: Dict = None,
        context: Dict = None
    ) -> EvidenceClassification:
        metadata = metadata or {}
        provenance = provenance or {}
        context = context or {}

        signals = []
        reasoning = []
        conflicts = []

        # 1. Run detectors
        mime_result = self.mime_detector.detect(file_path)
        metadata_result = self.metadata_analyzer.analyze(source_type, metadata)
        structure_result = self.structure_analyzer.analyze(content) if content else {}
        keyword_result = self.keyword_scorer.score(content) if content else {}
        ml_result = self.ml_classifier.predict(content) if content else {}

        signals.extend([
            {"source": "mime", "data": mime_result},
            {"source": "metadata", "data": metadata_result},
            {"source": "structure", "data": structure_result},
            {"source": "keywords", "data": keyword_result},
            {"source": "ml", "data": ml_result}
        ])

        # 2. Classification fusion
        category, confidence = self._fuse(
            metadata_result,
            structure_result,
            keyword_result,
            ml_result
        )
        category = self._validate_category(category)
        subtype = self._resolve_subtype(category, content)

        # 3. Quality & reliability
        quality_score = self._calculate_quality(metadata_result, structure_result, provenance)
        reliability_score = self._calculate_reliability(provenance)

        # 4. Conflict detection
        detected = [
            keyword_result.get("best_match"),
            ml_result.get("classification")
        ]
        detected = [d for d in detected if d]
        if len(set(detected)) > 1:
            conflicts.append(detected)
            reasoning.append("Multiple classifiers disagree")

        # 5. Determine governance status
        requires_review = (
            confidence < self.thresholds.get("auto_accept", 0.85)
            or quality_score < self.thresholds.get("quality_minimum", 0.60)
        )
        governance_status = "HUMAN_REVIEW" if requires_review else "CLASSIFIED"

        # 6. Constitutional checks (mandatory fields)
        checks = []
        mandatory = self.governance.get_mandatory_fields()
        # Ensure all mandatory fields are present in the result (we'll fill them later)
        # Actually, we check after building the object, but we can pre-check now.
        # For simplicity, we'll assume we have them; we'll validate after creation.

        # Build the object
        result = EvidenceClassification(
            evidence_id=str(uuid4()),
            category=category,
            subtype=subtype,
            confidence=round(confidence, 3),
            quality_score=round(quality_score, 3),
            reliability_score=round(reliability_score, 3),
            provenance=provenance,
            context=context,
            governance_status=governance_status,
            signals=signals,
            reasoning=reasoning,
            conflicts=conflicts,
            requires_human_review=requires_review
        )

        # Now validate mandatory fields and states
        mandatory_fields = self.governance.get_mandatory_fields()
        missing = [f for f in mandatory_fields if not getattr(result, f, None)]
        if missing:
            result.constitutional_checks.append(f"Missing mandatory fields: {missing}")
            result.governance_status = "QUARANTINED"

        valid_states = self.governance.get_governance_states()
        if result.governance_status not in valid_states:
            result.constitutional_checks.append(f"Invalid governance status: {result.governance_status}")
            result.governance_status = "QUARANTINED"

        # Add confidence/quality checks
        if confidence >= self.thresholds.get("auto_accept", 0.85):
            result.constitutional_checks.append("confidence_threshold_passed")
        else:
            result.constitutional_checks.append("confidence_threshold_failed")
        result.constitutional_checks.append("classification_completed")

        # Optional: enforce governance principles (simple example)
        for principle in self.governance.get_principles():
            if principle.get('id') == 'EVID-GOV-002' and not result.context:
                result.constitutional_checks.append(f"Violates {principle['id']}: {principle.get('rule')}")
                result.governance_status = "QUARANTINED"

        return result

    # -------------------------------------------------------------------------
    # HELPERS
    # -------------------------------------------------------------------------

    def _fuse(self, metadata, structure, keyword, ml):
        scores = {}
        def add(label, value, weight):
            if label:
                scores[label] = scores.get(label, 0) + value * weight

        add(metadata.get("source_type"), metadata.get("confidence", 0), self.weights.get("metadata", 0.30))
        add(keyword.get("best_match"), keyword.get("confidence", 0), self.weights.get("keywords", 0.20))
        add(ml.get("classification"), ml.get("confidence", 0), self.weights.get("ml", 0.25))
        if structure.get("patterns", {}).get("has_doi"):
            add("scientific", 0.8, self.weights.get("structure", 0.25))

        if not scores:
            return "unknown", 0.0
        best = max(scores, key=scores.get)
        return best, scores[best]

    def _validate_category(self, category):
        if self.taxonomy.is_valid_category(category):
            return category
        return "unknown"

    def _resolve_subtype(self, category, content):
        text = content.lower()
        subtypes = self.taxonomy.get_subtypes(category)
        # Simple keyword‑based resolution; could be improved with ML
        for subtype in subtypes:
            if subtype.replace('_', ' ') in text or subtype in text:
                return subtype
        return "unknown"

    def _calculate_quality(self, metadata, structure, provenance):
        score = 0.0
        if metadata:
            score += 0.3
        if structure:
            score += 0.3
        if provenance:
            score += 0.4
        return min(score, 1.0)

    def _calculate_reliability(self, provenance):
        if not provenance:
            return 0.3
        if provenance.get("verified"):
            return 0.9
        return 0.6

# =============================================================================
# TEST
# =============================================================================

if __name__ == "__main__":
    root = Path(__file__).parent.parent.parent.parent  # cameal_os/
    classifier = EvidenceClassifier(root_dir=root)

    sample_content = """
    Abstract: This study examines the impact of rainfall variability on maize yields.
    Methodology: We used satellite-based NDVI and household survey data.
    Results: We found a significant correlation between rainfall and yields.
    References: Smith et al. (2020), Jones (2021).
    """

    result = classifier.classify(
        file_path=Path("/tmp/sample.txt"),
        source_type="research_paper",
        content=sample_content,
        provenance={"source": "test"},
        context={
            "spatial": "County X",
            "temporal": "2026",
            "jurisdictional": "NDMA",
            "institutional": "TSM",
            "operational": "normal"
        }
    )
    print(result.to_yaml())
