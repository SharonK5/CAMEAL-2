"""
CAMEAL HITL Evidence Review

Purpose:
    Assemble and manage evidence packages for human adjudication.

Responsibilities:
    - Retrieve evidence linked to a case
    - Present evidence metadata
    - Track reviewer annotations
    - Record evidence acceptance/rejection
    - Maintain review history

Does NOT:
    - Generate decisions
    - Modify evidence
    - Resolve conflicts automatically
"""


from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Dict, List, Any, Optional
from uuid import uuid4


@dataclass
class EvidenceItem:
    evidence_id: str
    source: str
    evidence_type: str
    content_reference: str
    confidence: float
    provenance: Dict[str, Any]


@dataclass
class EvidenceAnnotation:
    annotation_id: str
    reviewer_id: str
    evidence_id: str
    action: str
    comment: str
    timestamp: str


@dataclass
class EvidenceReviewPackage:
    case_id: str
    evidence_items: List[EvidenceItem]
    annotations: List[EvidenceAnnotation]
    created_at: str
    completeness_score: float


class EvidenceReviewManager:
    """
    Manages evidence examination during HITL adjudication.
    """

    def __init__(self, evidence_repository=None):
        self.evidence_repository = evidence_repository
        self.reviews = {}


    def create_review_package(
        self,
        case_id: str,
        evidence_ids: List[str]
    ) -> EvidenceReviewPackage:

        evidence_items = []

        for evidence_id in evidence_ids:

            evidence = self._retrieve_evidence(
                evidence_id
            )

            if evidence:
                evidence_items.append(
                    self._convert_to_item(
                        evidence
                    )
                )


        package = EvidenceReviewPackage(
            case_id=case_id,
            evidence_items=evidence_items,
            annotations=[],
            created_at=self._timestamp(),
            completeness_score=
                self._calculate_completeness(
                    evidence_items
                )
        )

        self.reviews[case_id] = package

        return package



    def annotate_evidence(
        self,
        case_id: str,
        reviewer_id: str,
        evidence_id: str,
        action: str,
        comment: str
    ) -> EvidenceAnnotation:

        annotation = EvidenceAnnotation(
            annotation_id=str(uuid4()),
            reviewer_id=reviewer_id,
            evidence_id=evidence_id,
            action=action,
            comment=comment,
            timestamp=self._timestamp()
        )

        self.reviews[
            case_id
        ].annotations.append(
            annotation
        )

        return annotation



    def get_review_summary(
        self,
        case_id: str
    ) -> Dict[str, Any]:

        package = self.reviews.get(
            case_id
        )

        if not package:
            return {
                "status": "not_found"
            }


        return {

            "case_id": case_id,

            "evidence_count":
                len(package.evidence_items),

            "annotations":
                len(package.annotations),

            "completeness":
                package.completeness_score,

            "average_confidence":
                self._average_confidence(
                    package.evidence_items
                )
        }



    def verify_evidence_completeness(
        self,
        case_id: str
    ) -> Dict[str, Any]:

        package = self.reviews.get(
            case_id
        )

        missing = []

        if not package:
            return {
                "complete": False,
                "reason": "Package missing"
            }


        for item in package.evidence_items:

            if not item.provenance:
                missing.append(
                    item.evidence_id
                )


        return {

            "complete":
                len(missing) == 0,

            "missing_provenance":
                missing
        }



    def _retrieve_evidence(
        self,
        evidence_id: str
    ):

        if not self.evidence_repository:
            return None

        return (
            self.evidence_repository
            .get(evidence_id)
        )



    def _convert_to_item(
        self,
        evidence
    ) -> EvidenceItem:

        return EvidenceItem(

            evidence_id=
                evidence.get("id"),

            source=
                evidence.get(
                    "source",
                    "unknown"
                ),

            evidence_type=
                evidence.get(
                    "type",
                    "unknown"
                ),

            content_reference=
                evidence.get(
                    "location"
                ),

            confidence=
                evidence.get(
                    "confidence",
                    0.0
                ),

            provenance=
                evidence.get(
                    "provenance",
                    {}
                )
        )



    def _calculate_completeness(
        self,
        evidence_items
    ) -> float:

        if not evidence_items:
            return 0.0


        complete = 0

        for item in evidence_items:

            if (
                item.source
                and item.provenance
                and item.content_reference
            ):
                complete += 1


        return round(
            complete /
            len(evidence_items),
            2
        )



    def _average_confidence(
        self,
        evidence_items
    ) -> float:

        if not evidence_items:
            return 0.0


        return round(
            sum(
                item.confidence
                for item in evidence_items
            )
            /
            len(evidence_items),
            2
        )



    def _timestamp(self):

        return datetime.now(
            timezone.utc
        ).isoformat()
