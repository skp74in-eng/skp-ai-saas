from datetime import datetime
from backend.plugins.templates.base_plugin import BasePlugin


class AutomationPluginTemplate(BasePlugin):
    def __init__(self):
        super().__init__(name="Automation Plugin")

    async def automate_task(self, task: str):
        return {
            "task": task,
            "status": "completed",
            "completed_at": datetime.utcnow().isoformat()
        }


automation_plugin_template = AutomationPluginTemplate()