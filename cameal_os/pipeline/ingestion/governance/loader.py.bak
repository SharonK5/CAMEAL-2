import yaml
from pathlib import Path
from typing import Dict, List

class GovernanceLoader:
    """
    Loads governance rules from constitution YAML.
    """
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

    def get_description(self) -> str:
        return self.data.get('description', '')

    def get_domain(self) -> str:
        return self.data.get('domain', '')

    def get_artifact(self) -> str:
        return self.data.get('artifact', '')
