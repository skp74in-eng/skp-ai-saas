from datetime import datetime
from backend.plugins.templates.base_plugin import BasePlugin


class SchedulerPluginTemplate(BasePlugin):
    def __init__(self):
        super().__init__(name="Scheduler Plugin")

    async def schedule_task(self, task_name: str, run_time: str):
        return {
            "task": task_name,
            "run_time": run_time,
            "status": "scheduled",
            "timestamp": datetime.utcnow().isoformat()
        }


scheduler_plugin_template = SchedulerPluginTemplate()