"""
CAMEAL Escalation Rule Evaluator

Evaluates escalation conditions against incoming events.

Responsibilities:
- Compare events against governance parameters
- Identify triggered escalation rules
- Return explainable rule matches

Does NOT:
- Decide final escalation severity
- Assign humans
- Execute escalation workflows
"""

from dataclasses import dataclass
from typing import Dict, Any, List


@dataclass
class RuleMatch:
    """
    Represents a triggered escalation rule.
    """

    rule_id: str
    category: str
    severity: str
    message: str
    observed_value: Any
    threshold: Any


class RuleEvaluator:
    """
    Evaluates CAMEAL escalation rules.
    """


    def evaluate(
        self,
        event: Dict[str, Any],
        rules: Dict[str, Any]
    ) -> List[RuleMatch]:

        matches = []

        matches.extend(
            self._evaluate_confidence(
                event,
                rules
            )
        )

        matches.extend(
            self._evaluate_risk(
                event,
                rules
            )
        )

        matches.extend(
            self._evaluate_quality(
                event,
                rules
            )
        )

        matches.extend(
            self._evaluate_conflicts(
                event,
                rules
            )
        )

        matches.extend(
            self._evaluate_security(
                event,
                rules
            )
        )

        return matches


    # --------------------------------------------------
    # Confidence Rules
    # --------------------------------------------------

    def _evaluate_confidence(
        self,
        event,
        rules
    ):

        matches = []

        confidence = event.get(
            "confidence"
        )


        threshold = (
            rules
            .get("confidence", {})
            .get("automatic_review", {})
            .get("triggers", {})
            .get("below_threshold", {})
            .get("value")
        )


        if (
            confidence is not None
            and threshold is not None
            and confidence < threshold
        ):

            matches.append(

                RuleMatch(

                    rule_id="CONF-001",

                    category="confidence",

                    severity="high",

                    message=
                    "Confidence below escalation threshold.",

                    observed_value=confidence,

                    threshold=threshold
                )

            )


        return matches



    # --------------------------------------------------
    # Risk Rules
    # --------------------------------------------------

    def _evaluate_risk(
        self,
        event,
        rules
    ):

        matches = []

        risk = event.get(
            "risk_score"
        )


        threshold = (
            rules
            .get("risk", {})
            .get("thresholds", {})
            .get("high", {})
            .get("minimum_score")
        )


        if (
            risk is not None
            and threshold is not None
            and risk >= threshold
        ):

            matches.append(

                RuleMatch(

                    rule_id="RISK-001",

                    category="risk",

                    severity="high",

                    message=
                    "Risk score exceeds acceptable threshold.",

                    observed_value=risk,

                    threshold=threshold
                )

            )


        return matches



    # --------------------------------------------------
    # Quality Rules
    # --------------------------------------------------

    def _evaluate_quality(
        self,
        event,
        rules
    ):

        matches = []

        quality = event.get(
            "quality_score"
        )


        threshold = (
            rules
            .get("evidence", {})
            .get("quality", {})
            .get("review_required", {})
            .get("threshold")
        )


        if (
            quality is not None
            and threshold is not None
            and quality < threshold
        ):

            matches.append(

                RuleMatch(

                    rule_id="QUAL-001",

                    category="quality",

                    severity="warning",

                    message=
                    "Evidence quality requires review.",

                    observed_value=quality,

                    threshold=threshold
                )

            )


        return matches



    # --------------------------------------------------
    # Conflict Rules
    # --------------------------------------------------

    def _evaluate_conflicts(
        self,
        event,
        rules
    ):

        matches = []

        conflict = event.get(
            "conflict_score"
        )


        if (
            conflict is not None
            and conflict >= 0.70
        ):

            matches.append(

                RuleMatch(

                    rule_id="CONFLECT-001",

                    category="conflict",

                    severity="high",

                    message=
                    "Knowledge conflict requires adjudication.",

                    observed_value=conflict,

                    threshold=0.70
                )

            )


        return matches



    # --------------------------------------------------
    # Security Rules
    # --------------------------------------------------

    def _evaluate_security(
        self,
        event,
        rules
    ):

        matches = []

        security_event = event.get(
            "security_event"
        )


        if security_event:

            matches.append(

                RuleMatch(

                    rule_id="SEC-001",

                    category="security",

                    severity="critical",

                    message=
                    "Security event requires immediate review.",

                    observed_value=True,

                    threshold=True
                )

            )


        return matches
