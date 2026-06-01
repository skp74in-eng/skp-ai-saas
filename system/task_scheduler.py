from datetime import datetime


class TaskScheduler:
    async def schedule_task(self, task_name: str):
        return {
            "task": task_name,
            "scheduled_at": datetime.utcnow().isoformat()
        }


task_scheduler = TaskScheduler()