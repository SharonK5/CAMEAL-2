"""
CAMEAL Human Control Queue Metrics

Measures effectiveness, efficiency, accountability,
and learning value of escalation workflows.

"""

from datetime import datetime
from collections import Counter
from statistics import mean


class QueueMetrics:


    def __init__(self, escalations):

        self.escalations = escalations or []


    # ============================================================
    # 1. Volume Metrics
    # ============================================================

    def volume_metrics(self):

        total = len(self.escalations)

        severity_distribution = Counter(
            item.get(
                "severity",
                "unknown"
            )
            for item in self.escalations
        )


        domain_distribution = Counter(
            item.get(
                "domain",
                "unknown"
            )
            for item in self.escalations
        )


        return {

            "total_escalations": total,

            "severity_distribution":
                dict(severity_distribution),

            "domain_distribution":
                dict(domain_distribution),

            "daily_average":
                self._daily_average()

        }


    # ============================================================
    # 2. SLA Metrics
    # ============================================================

    def SLA_metrics(self):

        total = len(self.escalations)


        breached = sum(
            1
            for e in self.escalations
            if e.get(
                "sla_status"
            ) == "breached"
        )


        completed = [
            e.get(
                "resolution_hours"
            )
            for e in self.escalations
            if e.get(
                "resolution_hours"
            )
        ]


        return {

            "sla_compliance_rate":
                round(
                    (
                        total - breached
                    )
                    /
                    total,
                    3
                )
                if total else 1,


            "sla_breaches":
                breached,


            "average_resolution_hours":
                round(
                    mean(completed),
                    2
                )
                if completed else 0

        }


    # ============================================================
    # 3. Workload Metrics
    # ============================================================

    def workload_metrics(self):


        reviewer_load = Counter(

            e.get(
                "assigned_to",
                "unassigned"
            )

            for e in self.escalations

        )


        return {

            "reviewer_distribution":
                dict(reviewer_load),


            "unassigned_cases":

                reviewer_load.get(
                    "unassigned",
                    0
                ),


            "maximum_reviewer_load":

                max(
                    reviewer_load.values()
                )
                if reviewer_load
                else 0

        }


    # ============================================================
    # 4. Quality Metrics
    # ============================================================

    def quality_metrics(self):


        decisions = Counter(

            e.get(
                "decision",
                "pending"
            )

            for e in self.escalations

        )


        agreement_scores = [

            e.get(
                "reviewer_agreement"
            )

            for e in self.escalations

            if e.get(
                "reviewer_agreement"
            )
        ]


        return {


            "decision_distribution":
                dict(decisions),


            "average_reviewer_agreement":

                round(
                    mean(
                        agreement_scores
                    ),
                    3
                )

                if agreement_scores
                else None

        }


    # ============================================================
    # 5. Learning Metrics
    # ============================================================

    def learning_metrics(self):


        repeated_patterns = Counter(

            e.get(
                "trigger_type",
                "unknown"
            )

            for e in self.escalations

        )


        return {


            "common_escalation_causes":

                dict(
                    repeated_patterns
                ),


            "recurring_issue_count":

                sum(

                    1

                    for count
                    in repeated_patterns.values()

                    if count > 1

                )

        }


    # ============================================================
    # 6. Governance Metrics
    # ============================================================

    def governance_metrics(self):


        overrides = sum(

            1

            for e in self.escalations

            if e.get(
                "human_override"
            )
        )


        total = len(
            self.escalations
        )


        return {


            "human_override_rate":

                round(
                    overrides / total,
                    3
                )

                if total
                else 0,


            "audit_completeness":

                self._audit_completeness()

        }


    # ============================================================
    # Helpers
    # ============================================================

    def _daily_average(self):

        return len(
            self.escalations
        )


    def _audit_completeness(self):

        required = [

            "reviewer_identity",

            "decision",

            "timestamp",

            "justification"

        ]


        valid = 0


        for item in self.escalations:

            if all(
                field in item
                for field in required
            ):
                valid += 1


        return round(

            valid /
            len(self.escalations),

            3

        ) if self.escalations else 1
