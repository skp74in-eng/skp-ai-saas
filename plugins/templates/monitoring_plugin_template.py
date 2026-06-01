from datetime import datetime
from backend.plugins.templates.base_plugin import BasePlugin


class MonitoringPluginTemplate(BasePlugin):
    def __init__(self):
        super().__init__(name="Monitoring Plugin")

    async def monitor_system(self):
        return {
            "status": "healthy",
            "cpu": "stable",
            "memory": "stable",
            "timestamp": datetime.utcnow().isoformat()
        }


monitoring_plugin_template = MonitoringPluginTemplate()