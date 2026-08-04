"""
CAMEAL Expertise Matcher

Matches escalation requirements with qualified human reviewers.

Responsibilities:
- Extract required expertise from escalation context
- Score reviewer suitability
- Rank candidates
- Return qualified reviewers

Does NOT:
- Assign final ownership
- Override authority rules
- Approve decisions
"""

from dataclasses import dataclass
from typing import Dict, List


@dataclass
class ExpertProfile:
    """
    Human reviewer capability profile.
    """

    expert_id: str

    name: str

    roles: List[str]

    domains: List[str]

    skills: List[str]

    jurisdictions: List[str]

    certifications: List[str]

    experience_years: int

    authority_levels: List[str]


@dataclass
class ExpertiseMatch:

    expert_id: str

    score: float

    matched_skills: List[str]

    matched_domains: List[str]

    matched_jurisdictions: List[str]

    explanation: str



class ExpertiseMatcher:
    """
    Matches escalations with suitable experts.
    """

    def __init__(
        self,
        expert_registry: List[ExpertProfile]
    ):

        self.expert_registry = expert_registry


    def find_candidates(
        self,
        escalation: Dict,
        required_role: str = None
    ) -> List[ExpertiseMatch]:
        """
        Return ranked expert matches.
        """

        matches = []

        for expert in self.expert_registry:

            score = 0.0

            matched_skills = []

            matched_domains = []

            matched_jurisdictions = []


            # -----------------------------
            # Role matching
            # -----------------------------

            if (
                required_role
                and required_role in expert.roles
            ):
                score += 0.25


            # -----------------------------
            # Domain matching
            # -----------------------------

            domain = escalation.get(
                "domain"
            )

            if (
                domain
                and domain in expert.domains
            ):

                score += 0.30

                matched_domains.append(
                    domain
                )


            # -----------------------------
            # Skill matching
            # -----------------------------

            required_skills = escalation.get(
                "required_skills",
                []
            )

            for skill in required_skills:

                if skill in expert.skills:

                    score += 0.10

                    matched_skills.append(
                        skill
                    )


            # -----------------------------
            # Jurisdiction matching
            # -----------------------------

            jurisdiction = escalation.get(
                "jurisdiction"
            )

            if (
                jurisdiction
                and jurisdiction in expert.jurisdictions
            ):

                score += 0.15

                matched_jurisdictions.append(
                    jurisdiction
                )


            # -----------------------------
            # Experience factor
            # -----------------------------

            if expert.experience_years >= 10:

                score += 0.10

            elif expert.experience_years >= 5:

                score += 0.05


            # -----------------------------
            # Authority alignment
            # -----------------------------

            authority_required = escalation.get(
                "authority_level"
            )

            if (
                authority_required
                and authority_required
                in expert.authority_levels
            ):

                score += 0.10


            if score > 0:

                matches.append(
                    ExpertiseMatch(

                        expert_id=expert.expert_id,

                        score=min(
                            score,
                            1.0
                        ),

                        matched_skills=
                            matched_skills,

                        matched_domains=
                            matched_domains,

                        matched_jurisdictions=
                            matched_jurisdictions,

                        explanation=
                        self._explain_match(
                            score,
                            matched_skills,
                            matched_domains
                        )
                    )
                )


        return sorted(
            matches,
            key=lambda x: x.score,
            reverse=True
        )


    def _explain_match(
        self,
        score,
        skills,
        domains
    ) -> str:
        """
        Creates transparent matching explanation.
        """

        return (
            f"Match score {score:.2f}; "
            f"domain matches: {domains}; "
            f"skill matches: {skills}"
        )
