"""
CAMEAL Availability Manager

Determines whether an expert can receive
a HITL adjudication assignment.
"""


from datetime import datetime


class AvailabilityManager:


    def __init__(
        self,
        schedules,
        capacity
    ):
        self.schedules = schedules
        self.capacity = capacity


    def is_available(
        self,
        expert_id
    ):

        return (
            self._within_schedule(
                expert_id
            )
            and
            self._has_capacity(
                expert_id
            )
        )


    def _within_schedule(
        self,
        expert_id
    ):

        expert_schedule = (
            self.schedules
            .get(expert_id)
        )

        if not expert_schedule:
            return False

        today = (
            datetime.now()
            .strftime("%A")
            .lower()
        )

        return today in expert_schedule


    def _has_capacity(
        self,
        expert_id
    ):

        expert = (
            self.capacity
            .get(expert_id)
        )

        if not expert:
            return False


        return (
            expert["current"]["active_cases"]
            <
            expert["limits"]["active_cases"]["maximum"]
        )


    def availability_score(
        self,
        expert_id
    ):

        expert = self.capacity[expert_id]

        used = (
            expert["current"]["active_cases"]
        )

        maximum = (
            expert["limits"]
            ["active_cases"]
            ["maximum"]
        )

        return round(
            1 - (used / maximum),
            2
        )
