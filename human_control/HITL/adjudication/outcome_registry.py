"""
CAMEAL HITL Outcome Registry

Stores finalized human adjudication outcomes.

Responsibilities:
- Register decisions
- Preserve decision lineage
- Provide retrieval for audits
- Support learning feedback
- Maintain immutable outcome history

Does NOT:
- Create decisions
- Modify reviewer judgments
- Override adjudication results
"""

from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from typing import Dict, List, Any, Optional
import hashlib
import json



@dataclass(frozen=True)
class AdjudicationOutcomeRecord:
    """
    Immutable human decision record.
    """

    outcome_id: str

    case_id: str

    decision: str

    rationale: str

    reviewers: List[str]

    confidence: float

    evidence_ids: List[str]

    context_snapshot: Dict[str, Any]

    authority_basis: Dict[str, Any]

    disagreement_history: List[Dict[str, Any]]

    created_at: str

    integrity_hash: str



class OutcomeRegistry:
    """
    Registry for human adjudication outcomes.
    """


    def __init__(
        self
    ):

        self._outcomes: Dict[
            str,
            AdjudicationOutcomeRecord
        ] = {}



    def store(
        self,
        outcome
    ) -> AdjudicationOutcomeRecord:


        record_data = {

            "case_id":
                outcome.case_id,

            "decision":
                outcome.decision,

            "rationale":
                outcome.rationale,

            "reviewers":
                outcome.reviewers,

            "confidence":
                outcome.confidence,

            "timestamp":
                outcome.timestamp
        }


        outcome_id = self._generate_id(
            record_data
        )


        integrity_hash = (
            self._calculate_hash(
                record_data
            )
        )


        record = (
            AdjudicationOutcomeRecord(

                outcome_id=outcome_id,

                case_id=
                    outcome.case_id,

                decision=
                    outcome.decision,

                rationale=
                    outcome.rationale,

                reviewers=
                    outcome.reviewers,

                confidence=
                    outcome.confidence,

                evidence_ids=
                    getattr(
                        outcome,
                        "evidence_ids",
                        []
                    ),

                context_snapshot=
                    getattr(
                        outcome,
                        "context_snapshot",
                        {}
                    ),

                authority_basis=
                    getattr(
                        outcome,
                        "authority_basis",
                        {}
                    ),

                disagreement_history=
                    getattr(
                        outcome,
                        "disagreement_history",
                        []
                    ),

                created_at=
                    outcome.timestamp,

                integrity_hash=
                    integrity_hash
            )
        )


        self._outcomes[
            outcome_id
        ] = record


        return record



    def get(
        self,
        outcome_id: str
    ) -> Optional[
        AdjudicationOutcomeRecord
    ]:


        return self._outcomes.get(
            outcome_id
        )



    def get_by_case(
        self,
        case_id: str
    ) -> List[
        AdjudicationOutcomeRecord
    ]:


        return [

            outcome

            for outcome
            in self._outcomes.values()

            if outcome.case_id == case_id
        ]



    def verify_integrity(
        self,
        outcome_id: str
    ) -> bool:


        record = self.get(
            outcome_id
        )


        if not record:
            return False


        payload = {

            "case_id":
                record.case_id,

            "decision":
                record.decision,

            "rationale":
                record.rationale,

            "reviewers":
                record.reviewers,

            "confidence":
                record.confidence,

            "timestamp":
                record.created_at
        }


        return (
            self._calculate_hash(
                payload
            )
            ==
            record.integrity_hash
        )



    def list_all(
        self
    ) -> List[
        AdjudicationOutcomeRecord
    ]:


        return list(
            self._outcomes.values()
        )



    def export_learning_signal(
        self,
        outcome_id: str
    ) -> Dict[str, Any]:


        record = self.get(
            outcome_id
        )


        if not record:
            raise KeyError(
                "Outcome not found"
            )


        return {

            "case_id":
                record.case_id,

            "human_decision":
                record.decision,

            "confidence":
                record.confidence,

            "reviewer_count":
                len(
                    record.reviewers
                ),

            "disagreement_count":
                len(
                    record.disagreement_history
                ),

            "learning_timestamp":
                record.created_at
        }



    def _generate_id(
        self,
        data
    ):

        raw = json.dumps(
            data,
            sort_keys=True
        )

        return (
            "OUT-"
            +
            hashlib.sha256(
                raw.encode()
            )
            .hexdigest()[:12]
        )



    def _calculate_hash(
        self,
        data
    ):

        raw = json.dumps(
            data,
            sort_keys=True
        )


        return hashlib.sha256(
            raw.encode()
        ).hexdigest()
