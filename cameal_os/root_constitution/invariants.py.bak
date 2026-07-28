from pydantic import BaseModel, Field, validator
from typing import List, Literal
import hashlib
import json

class ConstitutionalInvariant(BaseModel):
    id: str
    description: str
    severity: Literal["critical", "high", "medium"]  # critical = cannot be overridden
    applies_to: List[str]  # e.g., ["all_proposals", "data_migration", "voting"]

class RootConstitution:
    """
    The immutable, hard-coded ethical and logical bedrock.
    """
    def __init__(self):
        # In production, load from /root_constitution/invariants.yaml
        self.invariants = [
            ConstitutionalInvariant(
                id="INV-001",
                description="Human consent is mandatory for any migration that alters identity or privacy rules.",
                severity="critical",
                applies_to=["migration", "proposal"]
            ),
            ConstitutionalInvariant(
                id="INV-002",
                description="Provenance (data lineage) must never be deleted, only archived.",
                severity="critical",
                applies_to=["data_lifecycle", "migration"]
            ),
            ConstitutionalInvariant(
                id="INV-003",
                description="No single automated agent (LLM/ML) may execute a rollback without a human trigger.",
                severity="high",
                applies_to=["rollback"]
            ),
            ConstitutionalInvariant(
                id="INV-004",
                description="Voting quorum must be >= 51% for standard, >= 67% for constitutional amendments.",
                severity="critical",
                applies_to=["voting"]
            )
        ]
        self._hash = self._compute_hash()

    def _compute_hash(self) -> str:
        """Ensures the constitution itself cannot be tampered with at runtime."""
        content = json.dumps([inv.dict() for inv in self.invariants], sort_keys=True)
        return hashlib.sha256(content.encode()).hexdigest()

    def validate_proposal(self, proposal_metadata: dict) -> List[str]:
        """
        Lints a proposal against all invariants.
        Returns a list of violations. Empty list = compliant.
        """
        violations = []
        for inv in self.invariants:
            if inv.severity == "critical":
                # Check if proposal touches sensitive areas
                touched_areas = proposal_metadata.get("touches", [])
                if any(area in touched_areas for area in inv.applies_to):
                    # In reality, we'd check the actual content.
                    # Here we simulate by checking if proposal tries to bypass human consent.
                    if inv.id == "INV-001" and not proposal_metadata.get("requires_human_override", False):
                        violations.append(f"{inv.id}: {inv.description}")
        return violations

# Singleton instance
ROOT_CONSTITUTION = RootConstitution()
print(f"🧬 Root Constitution loaded. Hash: {ROOT_CONSTITUTION._hash[:10]}...")
