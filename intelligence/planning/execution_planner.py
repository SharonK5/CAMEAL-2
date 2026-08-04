from uuid import uuid4

from .planner_schema import (
    ExecutionPlan,
    ExecutionStep
)


class ExecutionPlanner:
    """
    Converts intelligence output into
    executable plans.
    """

    def __init__(
        self,
        workflow_selector,
        strategy_selector,
        dependency_planner
    ):

        self.workflow_selector = workflow_selector
        self.strategy_selector = strategy_selector
        self.dependency_planner = dependency_planner


    def create_plan(
        self,
        intent_result,
        query_plan
    ):

        workflow = self.workflow_selector.select(
            intent_result.intent,
            intent_result.domain
        )


        strategy = self.strategy_selector.select(
            workflow
        )


        steps = self._build_steps(
            workflow
        )


        ordered_steps = self.dependency_planner.resolve(
            steps
        )


        return ExecutionPlan(

            plan_id=str(uuid4()),

            intent=intent_result.intent,

            workflow=workflow,

            strategy=strategy,

            steps=[
                ExecutionStep(name=s)
                for s in ordered_steps
            ],

            confidence=intent_result.confidence
        )


    def _build_steps(self, workflow):

        return [

            ExecutionStep(
                name="retrieve_evidence",
                component="evidence",
                operation="search"
            ),

            ExecutionStep(
                name="construct_context",
                component="construction",
                operation="build",
                dependencies=[
                    "retrieve_evidence"
                ]
            ),

        ]
