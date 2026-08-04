"""
CAMEAL Role Mapping Service

Maps escalation events to required human
responsibility roles.

Responsibilities:
- Resolve required reviewer role
- Identify authority level
- Match escalation category

Does NOT:
- Select individual users
- Check availability
- Assign workload
"""

from dataclasses import dataclass
from typing import Dict, List, Optional


@dataclass
class RoleRequirement:
    """
    Defines the human authority required
    for an escalation.
    """

    role: str

    authority_level: str

    domain: str

    responsibilities: List[str]

    approval_required: bool = False



class RoleMapper:
    """
    Resolves escalation events into
    human responsibility requirements.
    """


    def __init__(
        self,
        mappings: Dict
    ):

        self.mappings = mappings



    def resolve_role(
        self,
        escalation: Dict
    ) -> Optional[RoleRequirement]:
        """
        Determine required role.
        """

        domain = escalation.get(
            "domain"
        )

        issue = escalation.get(
            "issue_type"
        )

        risk = escalation.get(
            "severity",
            "medium"
        )


        domain_rules = (
            self.mappings
            .get(domain, {})
        )


        issue_rules = (
            domain_rules
            .get(issue, {})
        )


        if not issue_rules:

            return self._default_role(
                domain
            )


        return RoleRequirement(

            role=(
                issue_rules
                .get("role")
            ),

            authority_level=(
                issue_rules
                .get(
                    "authority_level",
                    "review"
                )
            ),

            domain=domain,

            responsibilities=(
                issue_rules
                .get(
                    "responsibilities",
                    []
                )
            ),

            approval_required=(
                risk == "critical"
                or issue_rules.get(
                    "approval_required",
                    False
                )
            )
        )



    def get_roles_for_domain(
        self,
        domain: str
    ) -> List[str]:
        """
        Return available roles for a domain.
        """

        domain_rules = (
            self.mappings
            .get(domain, {})
        )

        return [
            rule["role"]
            for rule in domain_rules.values()
            if "role" in rule
        ]



    def _default_role(
        self,
        domain: str
    ) -> RoleRequirement:
        """
        Fallback when no specific mapping exists.
        """

        return RoleRequirement(

            role="domain_reviewer",

            authority_level="review",

            domain=domain,

            responsibilities=[
                "validate",
                "assess",
                "recommend"
            ],

            approval_required=False
        )
