from .base import BaseMemory


class TaskMemory(BaseMemory):

    def __init__(self):

        self.tasks = []


    def record_task(
        self,
        task_type,
        execution_plan,
        result,
        confidence
    ):

        self.tasks.append(
            {
                "task_type": task_type,
                "execution_plan": execution_plan,
                "result": result,
                "confidence": confidence
            }
        )


    def find_similar_tasks(
        self,
        task_type
    ):

        return [
            t for t in self.tasks
            if t["task_type"] == task_type
        ]
