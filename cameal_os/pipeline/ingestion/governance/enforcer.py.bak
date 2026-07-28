import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent.parent.parent / "knowledge"))
from enforcement_engine import ConstitutionEnforcementEngine

class GovernanceEnforcer:
    """
    Enforces constitutional rules during ingestion.
    """
    def __init__(self):
        self.enforcer = ConstitutionEnforcementEngine(
            root_dir=Path(__file__).parent.parent.parent.parent
        )

    def validate(self, context: dict) -> bool:
        """
        Return True if context is constitutionally valid.
        """
        payload = {"context": context, "confidence": 0.9}
        violations = self.enforcer.validate_query(payload)
        return len(violations) == 0
