import re
import magic
from pathlib import Path
from typing import Dict, Optional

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
    def analyze(self, source_type: str, metadata: Dict) -> Dict:
        signals = []
        confidence = 0.0
        if source_type:
            signals.append({"source_type": source_type})
            confidence += 0.7
        if metadata.get('classification_hint'):
            signals.append({"hint": metadata['classification_hint']})
            confidence += 0.3
        confidence = min(confidence / 2, 1.0)
        return {
            "signals": signals,
            "confidence": confidence,
            "source_type": source_type
        }

class StructureAnalyzer:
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
            "scientific_signal": False
        }
        # Compute scientific signal if DOI + Abstract + References
        if patterns["has_doi"] and patterns["has_abstract"] and patterns["has_references"]:
            patterns["scientific_signal"] = True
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
        self.model_path = model_path
        self.vectorizer = None
        self.model = None
        self.labels = ["policy", "scientific", "environmental", "administrative", "survey"]
        self.is_trained = False
        if model_path and model_path.exists():
            import pickle
            with open(model_path, 'rb') as f:
                self.vectorizer, self.model = pickle.load(f)
                self.is_trained = True

    def predict(self, content: str) -> Dict:
        if not self.is_trained or not content.strip():
            return {"classification": None, "confidence": 0.0}
        from sklearn.feature_extraction.text import TfidfVectorizer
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
