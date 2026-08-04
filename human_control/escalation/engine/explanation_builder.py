"""
CAMEAL Escalation Explanation Builder

Creates human-readable explanations for escalation decisions.

Responsibilities:
- Translate technical triggers into understandable reasons
- Capture violated thresholds
- Summarize supporting evidence
- Produce audit-ready explanations

Does NOT:
- Decide escalation
- Modify severity
- Override rules
"""

from datetime import datetime, timezone


class ExplanationBuilder:
    """
    Builds explanations for escalation events.
    """


    RULE_DESCRIPTIONS = {

        "low_confidence":
            "The system confidence level is below the acceptable threshold.",

        "high_risk":
            "The assessed risk exceeds the permitted operational threshold.",

        "conflicting_evidence":
            "Conflicting evidence requires human adjudication.",

        "quality_failure":
            "Evidence quality does not meet minimum requirements.",

        "security_event":
            "A security condition requires human intervention.",

        "policy_violation":
            "A governance or policy constraint has been triggered."

    }


    def build(
        self,
        escalation_result: dict,
        event: dict,
        rules: dict | None = None
    ) -> dict:
        """
        Generate explanation artifact.
        """


        reasons = escalation_result.get(
            "reasons",
            []
        )


        explanation = {

            "explanation_id":
                self._generate_id(),


            "timestamp":
                datetime.now(
                    timezone.utc
                ).isoformat(),


            "summary":
                self._build_summary(
                    escalation_result
                ),


            "severity":
                escalation_result.get(
                    "severity"
                ),


            "priority":
                escalation_result.get(
                    "priority"
                ),


            "trigger_reasons":
                self._translate_reasons(
                    reasons
                ),


            "evidence_context":
                self._extract_context(
                    event
                ),


            "threshold_analysis":
                self._build_threshold_analysis(
                    event,
                    rules
                ),


            "recommended_action":
                self._recommend_action(
                    escalation_result
                )

        }


        return explanation



    def _build_summary(
        self,
        result
    ):

        severity = result.get(
            "severity",
            "unknown"
        )

        return (
            f"CAMEAL generated a "
            f"{severity} escalation "
            f"based on evaluated system signals."
        )



    def _translate_reasons(
        self,
        reasons
    ):

        return [

            {
                "trigger": reason,

                "description":
                    self.RULE_DESCRIPTIONS.get(
                        reason,
                        "System rule triggered."
                    )

            }

            for reason in reasons

        ]



    def _extract_context(
        self,
        event
    ):

        return {

            "domain":
                event.get(
                    "domain"
                ),

            "context_id":
                event.get(
                    "context_id"
                ),

            "risk_score":
                event.get(
                    "risk_score"
                ),

            "confidence":
                event.get(
                    "confidence"
                ),

            "quality_score":
                event.get(
                    "quality_score"
                )

        }



    def _build_threshold_analysis(
        self,
        event,
        rules
    ):

        if not rules:
            return {}


        return {

            "confidence":

                {

                    "observed":
                        event.get(
                            "confidence"
                        ),

                    "threshold":
                        rules.get(
                            "confidence_threshold"
                        )

                },


            "risk":

                {

                    "observed":
                        event.get(
                            "risk_score"
                        ),

                    "threshold":
                        rules.get(
                            "risk_threshold"
                        )

                }

        }



    def _recommend_action(
        self,
        result
    ):

        severity = result.get(
            "severity"
        )


        actions = {

            "critical":
                "Immediate human review required.",

            "high":
                "Assign domain reviewer.",

            "warning":
                "Monitor and review if conditions persist.",

            "informational":
                "Record and continue monitoring."

        }


        return actions.get(
            severity,
            "Review escalation."
        )



    def _generate_id(
        self
    ):

        timestamp = datetime.now(
            timezone.utc
        ).strftime("%Y%m%d%H%M%S")

        return f"EXP-{timestamp}"
