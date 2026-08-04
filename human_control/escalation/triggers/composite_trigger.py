"""
CAMEAL Composite Escalation Trigger

Combines multiple trigger outcomes to identify
complex escalation scenarios.

Responsibilities:
- Evaluate relationships between trigger results
- Apply logical conditions
- Generate composite escalation events

Does NOT:
- Assign reviewers
- Create workflows
- Execute escalation
"""

from dataclasses import dataclass
from typing import List, Dict, Any


@dataclass
class CompositeEscalationEvent:
    triggered: bool
    name: str
    severity: str
    reason: str
    matched_triggers: List[str]
    metadata: Dict[str, Any]


class CompositeTrigger:
    """
    Evaluates combined trigger conditions.
    """

    def __init__(self, rules: List[Dict[str, Any]]):
        self.rules = rules


    @property
    def name(self):
        return "composite_trigger"


    def evaluate(
        self,
        trigger_events: List[Dict[str, Any]]
    ) -> List[CompositeEscalationEvent]:

        results = []

        for rule in self.rules:

            matched = self._match_rule(
                rule,
                trigger_events
            )

            if matched:

                results.append(
                    CompositeEscalationEvent(
                        triggered=True,
                        name=rule["name"],
                        severity=rule["severity"],
                        reason=rule["reason"],
                        matched_triggers=[
                            item["trigger"]
                            for item in matched
                        ],
                        metadata={
                            "rule_id": rule.get(
                                "id"
                            )
                        }
                    )
                )

        return results


    def _match_rule(
        self,
        rule: Dict[str, Any],
        events: List[Dict[str, Any]]
    ):

        required = rule.get(
            "requires",
            []
        )

        matched = []

        for event in events:

            if event.get(
                "trigger"
            ) in required:

                matched.append(event)


        if rule.get(
            "operator"
        ) == "AND":

            if len(matched) == len(required):
                return matched


        if rule.get(
            "operator"
        ) == "OR":

            if len(matched) > 0:
                return matched


        return None
