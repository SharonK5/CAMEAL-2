from datetime import datetime


class WorkloadTracker:

    def __init__(self, capacity_store):
        self.capacity_store = capacity_store


    def add_case(
        self,
        expert_id,
        severity
    ):

        expert = self.capacity_store[expert_id]

        expert["active_cases"] += 1

        if severity == "critical":
            expert["critical_cases"] += 1


    def remove_case(
        self,
        expert_id,
        severity
    ):

        expert = self.capacity_store[expert_id]

        expert["active_cases"] -= 1

        if severity == "critical":
            expert["critical_cases"] -= 1
