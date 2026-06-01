from datetime import datetime

class TaskScheduler:
    async def create_task(self, task_name: str):
        return {
            "task": task_name,
            "created_at": datetime.utcnow().isoformat()
        }

task_scheduler = TaskScheduler()