"""
CAMEAL Dynamic Execution Engine

Dependency Resolver

Builds a valid execution order from stage dependencies.
"""

from __future__ import annotations

from collections import defaultdict, deque
from typing import Dict, List


class DependencyResolver:
    """
    Resolves stage dependencies using topological sorting.
    """

    def resolve(
        self,
        stages: List[dict]
    ) -> List[str]:
        """
        Parameters
        ----------
        stages:
            Example:

            [
                {
                    "id": "normalize",
                    "depends_on": []
                },
                {
                    "id": "infer",
                    "depends_on": ["normalize"]
                }
            ]
        """

        graph = defaultdict(list)
        indegree = defaultdict(int)

        for stage in stages:
            stage_id = stage["id"]

            indegree.setdefault(stage_id, 0)

            for dependency in stage.get(
                "depends_on",
                []
            ):

                graph[dependency].append(stage_id)

                indegree[stage_id] += 1

        queue = deque(
            node
            for node, degree in indegree.items()
            if degree == 0
        )

        order = []

        while queue:

            node = queue.popleft()

            order.append(node)

            for neighbour in graph[node]:

                indegree[neighbour] -= 1

                if indegree[neighbour] == 0:

                    queue.append(neighbour)

        if len(order) != len(indegree):

            raise RuntimeError(
                "Circular stage dependency detected."
            )

        return order
