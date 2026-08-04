from typing import Dict, Any


class PlannerRegistry:
    """
    Registry for workflow planners.

    Planners translate:
    
        Intent + Context
              |
              v
        Execution Plan
    """

    def __init__(self):
        self._planners: Dict[str, Any] = {}


    def register(
        self,
        name: str,
        planner: Any
    ):
        self._planners[name] = planner


    def get(
        self,
        name: str
    ):
        return self._planners.get(name)


    def list(self):
        return list(self._planners.keys())
