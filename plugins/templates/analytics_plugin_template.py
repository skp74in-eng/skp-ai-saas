from datetime import datetime
from backend.plugins.templates.base_plugin import BasePlugin


class AnalyticsPluginTemplate(BasePlugin):
    def __init__(self):
        super().__init__(name="Analytics Plugin")

    async def generate_report(self):
        return {
            "report": "analytics_report",
            "generated_at": datetime.utcnow().isoformat()
        }


analytics_plugin_template = AnalyticsPluginTemplate()