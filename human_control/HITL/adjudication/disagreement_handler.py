"""
CAMEAL HITL Disagreement Handler

Manages disagreement between human reviewers.

Responsibilities:
- Detect disagreement
- Classify disagreement type
- Measure disagreement severity
- Recommend resolution path
- Trigger escalation
- Preserve dissent records

Does NOT:
- Override expert decisions
- Select reviewers
- Force consensus
"""


from dataclasses import dataclass, field
from typing import Dict, List, Any
from datetime import datetime, timezone



@dataclass
class DisagreementRecord:

    case_id: str

    disagreement_type: str

    reviewers: List[str]

    decisions: Dict[str, str]

    severity: str

    resolution_action: str

    timestamp: str

    resolved: bool = False



class DisagreementHandler:
    """
    Handles conflicting human judgments.
    """



    def __init__(
        self,
        policy,
        escalation_engine,
        audit_logger
    ):

        self.policy = policy

        self.escalation_engine = (
            escalation_engine
        )

        self.audit_logger = (
            audit_logger
        )

        self.records = []



    def evaluate(
        self,
        case_id: str,
        decisions: List[Dict[str, Any]]
    ) -> DisagreementRecord:


        decision_map = {

            d["reviewer_id"]:
                d["decision"]

            for d in decisions
        }


        disagreement_type = (
            self._classify(
                decision_map
            )
        )


        severity = (
            self._severity(
                decision_map
            )
        )


        action = (
            self._resolution_action(
                severity
            )
        )


        record = DisagreementRecord(

            case_id=case_id,

            disagreement_type=
                disagreement_type,

            reviewers=
                list(
                    decision_map.keys()
                ),

            decisions=
                decision_map,

            severity=
                severity,

            resolution_action=
                action,

            timestamp=
                datetime.now(
                    timezone.utc
                ).isoformat()
        )


        self.records.append(
            record
        )


        self.audit_logger.record(

            case_id,

            {
                "event":
                    "DISAGREEMENT_DETECTED",

                "type":
                    disagreement_type,

                "severity":
                    severity
            }
        )


        if action == "ESCALATE":

            self.escalation_engine.trigger(

                case_id,

                reason=
                    "Expert disagreement"
            )


        return record



    def resolve(
        self,
        case_id: str,
        resolution: str,
        authority: str
    ):


        record = self._find(
            case_id
        )


        record.resolved = True


        self.audit_logger.record(

            case_id,

            {
                "event":
                    "DISAGREEMENT_RESOLVED",

                "resolution":
                    resolution,

                "authority":
                    authority
            }
        )


        return record



    def _classify(
        self,
        decisions
    ):


        values = set(
            decisions.values()
        )


        if len(values) <= 1:

            return "NO_DISAGREEMENT"


        if (
            "approve" in values
            and
            "reject" in values
        ):

            return (
                "DECISION_CONFLICT"
            )


        if (
            "uncertain" in values
        ):

            return (
                "EVIDENCE_UNCERTAINTY"
            )


        return (
            "INTERPRETATION_DIFFERENCE"
        )



    def _severity(
        self,
        decisions
    ):


        total = len(
            decisions
        )


        unique = len(
            set(
                decisions.values()
            )
        )


        if total == 0:

            return "none"


        disagreement_ratio = (
            unique / total
        )


        if disagreement_ratio >= 1:

            return "high"


        if disagreement_ratio > 0.5:

            return "medium"


        return "low"



    def _resolution_action(
        self,
        severity
    ):


        actions = {

            "low":
                "DOCUMENT",

            "medium":
                "ADDITIONAL_REVIEW",

            "high":
                "ESCALATE",

            "none":
                "NONE"
        }


        return actions.get(
            severity,
            "ESCALATE"
        )



    def _find(
        self,
        case_id
    ):

        for record in self.records:

            if record.case_id == case_id:

                return record


        raise KeyError(
            "Disagreement record not found"
        )
