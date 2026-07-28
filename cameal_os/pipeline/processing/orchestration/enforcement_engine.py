import yaml
from pathlib import Path
from typing import Dict, List

class ConstitutionalEnforcer:
    """
    Reads the constitution YAMLs and validates actions/evidence
    against them.
    """
    def __init__(self):
        # This file is in: cameal_os/pipeline/processing/orchestration/
        # So we go up 4 levels to reach cameal_os/
        self.root = Path(__file__).parent.parent.parent.parent
        self.knowledge_path = self.root / "knowledge"
        self.constitution_path = self.knowledge_path / "constitution"
        self.context_cache = {}
        self.invariants = []
        self._load_constitution()

    def _load_constitution(self):
        # Load invariants
        inv_path = self.constitution_path / "core" / "invariants.yaml"
        if inv_path.exists():
            with open(inv_path, 'r') as f:
                data = yaml.safe_load(f)
                self.invariants = data.get('invariants', [])

        # Load context schemas (the 5 dimensions)
        context_dir = self.constitution_path / "context"
        if context_dir.exists():
            for yaml_file in context_dir.glob("*.yaml"):
                with open(yaml_file, 'r') as f:
                    data = yaml.safe_load(f)
                    dim = data.get('dimension')
                    if dim:
                        self.context_cache[dim] = data

    def validate_context(self, payload: Dict) -> List[str]:
        violations = []
        context = payload.get('context', {})
        missing = [dim for dim in self.context_cache.keys() if dim not in context]
        if missing:
            violations.append(f"Missing context dimensions: {', '.join(missing)}")
        return violations

    def validate_confidence(self, payload: Dict) -> List[str]:
        violations = []
        confidence = payload.get('confidence', 0.0)
        if confidence is None:
            confidence = 0.0  # treat missing confidence as zero
        for inv in self.invariants:
            if inv.get('id') == 'INV-002' and confidence < 0.75:
                violations.append(f"[{inv['id']}] {inv['description']} (Got: {confidence})")
        return violations

    def validate(self, payload: Dict) -> List[str]:
        errors = []
        errors.extend(self.validate_context(payload))
        errors.extend(self.validate_confidence(payload))
        return errors

ENFORCER = ConstitutionalEnforcer()
