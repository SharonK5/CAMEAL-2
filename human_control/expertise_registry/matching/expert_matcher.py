"""
CAMEAL Expert Matcher

Finds eligible adjudicators based on
hard requirements.
"""

from typing import List, Dict


class ExpertMatcher:


    def __init__(
        self,
        expert_registry,
        conflict_checker,
        authority_validator
    ):

        self.expert_registry = expert_registry
        self.conflict_checker = conflict_checker
        self.authority_validator = authority_validator


    def find_candidates(
        self,
        case: Dict
    ) -> List[Dict]:

        candidates = []

        for expert in self.expert_registry:


            if not self._domain_match(
                expert,
                case
            ):
                continue


            if not self._competency_match(
                expert,
                case
            ):
                continue


            if not self.authority_validator.check(
                expert,
                case
            ):
                continue


            if self.conflict_checker.has_conflict(
                expert,
                case
            ):
                continue


            candidates.append(expert)


        return candidates


    def _domain_match(
        self,
        expert,
        case
    ):

        return (
            case["domain"]
            in expert["domains"]
        )


    def _competency_match(
        self,
        expert,
        case
    ):

        required = case.get(
            "required_competency"
        )

        return (
            required is None
            or
            required in expert["competencies"]
        )
