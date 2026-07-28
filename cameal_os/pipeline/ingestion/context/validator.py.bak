from typing import Dict, List
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent.parent.parent / "knowledge"))
from enforcement_engine import ConstitutionEnforcementEngine

class ContextValidator:
    """
    Validates context completeness and registry compliance using the constitution.
    """

    def __init__(self):
        self.enforcer = ConstitutionEnforcementEngine(
            root_dir=Path(__file__).parent.parent.parent.parent
        )

    def validate(self, context: Dict) -> List[str]:
        """
        Returns a list of violations (empty if valid).
        """
        payload = {"context": context, "confidence": 0.9}
        return self.enforcer.validate_query(payload)
