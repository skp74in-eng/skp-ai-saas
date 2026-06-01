class TaskMemory:
    def __init__(self):
        self.tasks = []

    async def remember_task(self, task: str):
        self.tasks.append(task)

        return {
            "task": task,
            "status": "stored"
        }


task_memory = TaskMemory()