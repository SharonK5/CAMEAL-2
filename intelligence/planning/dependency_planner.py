from collections import defaultdict, deque


class DependencyPlanner:
    """
    Resolves execution dependencies.
    """

    def resolve(self, steps):

        graph = defaultdict(list)
        incoming = defaultdict(int)


        for step in steps:

            for dependency in step.dependencies:

                graph[dependency].append(step.name)
                incoming[step.name] += 1


        queue = deque(
            [
                s.name
                for s in steps
                if incoming[s.name] == 0
            ]
        )


        ordered = []


        while queue:

            node = queue.popleft()

            ordered.append(node)

            for child in graph[node]:

                incoming[child] -= 1

                if incoming[child] == 0:
                    queue.append(child)


        return ordered
