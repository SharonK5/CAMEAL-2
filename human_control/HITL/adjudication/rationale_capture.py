"""
CAMEAL HITL Rationale Capture Engine

Captures human reasoning behind adjudication decisions.

Responsibilities:
- Record reviewer justification
- Link rationale to evidence
- Capture assumptions
- Record uncertainty
- Capture dissent
- Generate explainability artifacts

Does NOT:
- Make decisions
- Modify reviewer inputs
- Resolve disagreements
"""


from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Dict, List, Any



@dataclass
class RationaleRecord:
    """
    Immutable human reasoning record.
    """

    case_id: str

    reviewer_id: str

    decision: str

    rationale: str

    evidence_considered: List[str]

    contextual_factors: Dict[str, Any]

    assumptions: List[str]

    uncertainties: List[str]

    confidence: float

    alternatives_considered: List[str]

    timestamp: str



@dataclass
class ConsolidatedRationale:

    case_id: str

    summary: str

    supporting_reasons: List[str]

    conflicting_views: List[str]

    evidence_links: List[str]

    confidence: float

    timestamp: str



class RationaleCaptureEngine:
    """
    Captures and manages adjudication reasoning.
    """


    def __init__(
        self,
        provenance_store,
        validation_rules=None
    ):

        self.provenance_store = (
            provenance_store
        )

        self.validation_rules = (
            validation_rules or {}
        )

        self.records = []



    def capture(
        self,
        case_id: str,
        reviewer_id: str,
        decision: str,
        rationale: str,
        evidence: List[str],
        context: Dict[str, Any],
        confidence: float,
        assumptions=None,
        uncertainties=None,
        alternatives=None
    ) -> RationaleRecord:


        self._validate(
            rationale,
            evidence,
            confidence
        )


        record = RationaleRecord(

            case_id=case_id,

            reviewer_id=reviewer_id,

            decision=decision,

            rationale=rationale,

            evidence_considered=evidence,

            contextual_factors=context,

            assumptions=
                assumptions or [],

            uncertainties=
                uncertainties or [],

            confidence=confidence,

            alternatives_considered=
                alternatives or [],

            timestamp=datetime.now(
                timezone.utc
            ).isoformat()
        )


        self.records.append(
            record
        )


        self.provenance_store.store(
            {
                "type":
                    "HITL_RATIONALE",

                "record":
                    record.__dict__
            }
        )


        return record



    def consolidate(
        self,
        case_id: str
    ) -> ConsolidatedRationale:


        case_records = [

            r for r in self.records

            if r.case_id == case_id

        ]


        if not case_records:

            raise ValueError(
                "No rationale records found"
            )


        supporting = []

        conflicting = []

        evidence = []


        decisions = {}



        for record in case_records:

            decisions.setdefault(
                record.decision,
                []
            ).append(
                record.reviewer_id
            )


            supporting.append(
                record.rationale
            )


            evidence.extend(
                record.evidence_considered
            )



        if len(decisions) > 1:

            conflicting = list(
                decisions.keys()
            )


        confidence = sum(

            r.confidence

            for r in case_records

        ) / len(case_records)



        return ConsolidatedRationale(

            case_id=case_id,

            summary=
                self._create_summary(
                    supporting
                ),

            supporting_reasons=
                supporting,

            conflicting_views=
                conflicting,

            evidence_links=
                list(
                    set(evidence)
                ),

            confidence=
                round(
                    confidence,
                    3
                ),

            timestamp=datetime.now(
                timezone.utc
            ).isoformat()
        )



    def _validate(
        self,
        rationale,
        evidence,
        confidence
    ):


        if not rationale:

            raise ValueError(
                "Rationale required"
            )


        if not evidence:

            raise ValueError(
                "Evidence reference required"
            )


        if confidence < 0 or confidence > 1:

            raise ValueError(
                "Confidence must be between 0 and 1"
            )



    def _create_summary(
        self,
        reasons
    ):

        return (
            " | ".join(reasons)
        )
