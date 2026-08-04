"""
CAMEAL Expert Conflict Checker

Detects conflicts of interest before HITL assignment.

Responsibilities:
- Match expert declarations against case attributes
- Apply governance rules
- Generate conflict assessment

Does NOT:
- Assign experts
- Override governance decisions
"""


from dataclasses import dataclass
from typing import List, Dict, Any


@dataclass
class ConflictFinding:

    expert_id: str
    conflict_type: str
    severity: str
    action: str
    explanation: str


class ConflictChecker:


    def __init__(
        self,
        declarations: Dict,
        rules: Dict
    ):

        self.declarations = declarations
        self.rules = rules



    def check(
        self,
        expert_id: str,
        case: Dict[str, Any]
    ) -> List[ConflictFinding]:


        findings = []

        expert_conflicts = (
            self.declarations
            .get(expert_id, {})
        )


        for conflict_type, items in expert_conflicts.items():

            for item in items:

                if self._matches_case(
                    item,
                    case
                ):

                    rule = self.rules.get(
                        conflict_type
                    )

                    if rule:

                        findings.append(
                            ConflictFinding(

                                expert_id=expert_id,

                                conflict_type=
                                    conflict_type,

                                severity=
                                    rule["severity"],

                                action=
                                    rule["action"],

                                explanation=
                                    rule["description"]
                            )
                        )

        return findings



    def _matches_case(
        self,
        declaration,
        case
    ):

        affected_entities = case.get(
            "organizations",
            []
        )

        organization_id = declaration.get(
            "organization_id"
        )


        return (
            organization_id in affected_entities
        )
