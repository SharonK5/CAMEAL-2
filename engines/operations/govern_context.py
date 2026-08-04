class GovernContextOperation(BaseOperation):

    name = "govern_context"


    def build_pipeline(self):

        return [
            "policy_evaluation",
            "risk_assessment",
            "severity_analysis",
            "approval_check",
            "hitl_routing",
            "decision_generation",
            "audit_logging"
        ]
