import uuid
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class TaskManager:

    def __init__(self):

        self.tasks = []

    def create_task(
        self,
        title: str,
        priority: str = "medium"
    ):

        task = {
            "task_id": str(uuid.uuid4()),
            "title": title,
            "priority": priority,
            "status": "pending",
            "created_at": datetime.utcnow().isoformat()
        }

        self.tasks.append(task)

        logger.info(f"Task created: {title}")

        return task

    def complete_task(
        self,
        task_id: str
    ):

        for task in self.tasks:

            if task["task_id"] == task_id:

                task["status"] = "completed"

                return {
                    "success": True,
                    "task": task
                }

        return {
            "success": False,
            "error": "Task not found"
        }

    def get_tasks(self):

        return self.tasks