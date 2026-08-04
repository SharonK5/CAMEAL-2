"""
CAMEAL HITL Conflict Analysis Engine

Purpose:
Analyze disagreements requiring human adjudication.

Does:
- Detect conflict types
- Compare competing claims
- Score conflict severity
- Prepare adjudication package

Does NOT:
- Resolve conflicts
- Override evidence
- Make decisions
"""


from dataclasses import dataclass, field
from typing import List, Dict, Any
from enum import Enum


class ConflictType(Enum):

    EVIDENCE = "evidence"
    CONTEXT = "context"
    MODEL = "model"
    RULE = "rule"
    HUMAN = "human"
    TEMPORAL = "temporal"
    JURISDICTIONAL = "jurisdictional"


class ConflictSeverity(Enum):

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass
class ConflictFinding:

    conflict_id: str

    conflict_type: ConflictType

    severity: ConflictSeverity

    description: str

    claims: List[Dict[str, Any]]

    affected_dimensions: List[str]

    confidence_gap: float = 0.0

    requires_human_review: bool = False



@dataclass
class ConflictReport:

    case_id: str

    conflicts: List[ConflictFinding]

    overall_severity: ConflictSeverity

    requires_adjudication: bool



class ConflictAnalyzer:


    def __init__(
        self,
        severity_threshold=0.25
    ):

        self.severity_threshold = (
            severity_threshold
        )


    def analyze(
        self,
        case_id: str,
        claims: List[Dict[str, Any]]
    ) -> ConflictReport:


        conflicts = []


        conflicts.extend(
            self._detect_value_conflicts(
                claims
            )
        )


        conflicts.extend(
            self._detect_confidence_conflicts(
                claims
            )
        )


        severity = (
            self._calculate_severity(
                conflicts
            )
        )


        return ConflictReport(

            case_id=case_id,

            conflicts=conflicts,

            overall_severity=severity,

            requires_adjudication=(
                severity in [
                    ConflictSeverity.HIGH,
                    ConflictSeverity.CRITICAL
                ]
            )
        )


    def _detect_value_conflicts(
        self,
        claims
    ):

        conflicts=[]


        grouped={}


        for claim in claims:

            key = claim.get(
                "dimension"
            )

            grouped.setdefault(
                key,
                []
            ).append(
                claim
            )


        for dimension, items in grouped.items():

            values = set(
                item.get("value")
                for item in items
            )


            if len(values) > 1:

                conflicts.append(

                    ConflictFinding(

                        conflict_id=
                        f"{dimension}-001",

                        conflict_type=
                        ConflictType.CONTEXT,

                        severity=
                        ConflictSeverity.HIGH,

                        description=
                        (
                            f"Conflicting values "
                            f"detected for {dimension}"
                        ),

                        claims=items,

                        affected_dimensions=[
                            dimension
                        ],

                        requires_human_review=True
                    )
                )


        return conflicts



    def _detect_confidence_conflicts(
        self,
        claims
    ):


        conflicts=[]


        confidences=[
            c.get(
                "confidence",
                0
            )
            for c in claims
        ]


        if not confidences:

            return conflicts


        gap = (
            max(confidences)
            -
            min(confidences)
        )


        if gap >= self.severity_threshold:


            conflicts.append(

                ConflictFinding(

                    conflict_id="CONF-001",

                    conflict_type=
                    ConflictType.MODEL,

                    severity=
                    ConflictSeverity.MEDIUM,

                    description=
                    (
                        "Large confidence "
                        "difference detected "
                        "between claims."
                    ),

                    claims=claims,

                    affected_dimensions=[],

                    confidence_gap=gap,

                    requires_human_review=True
                )
            )


        return conflicts



    def _calculate_severity(
        self,
        conflicts
    ):


        if not conflicts:

            return ConflictSeverity.LOW


        severity_order = {

            ConflictSeverity.LOW:1,

            ConflictSeverity.MEDIUM:2,

            ConflictSeverity.HIGH:3,

            ConflictSeverity.CRITICAL:4
        }


        highest=max(

            conflicts,

            key=lambda c:
            severity_order[
                c.severity
            ]

        )


        return highest.severity
