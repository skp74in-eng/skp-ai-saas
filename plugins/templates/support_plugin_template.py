from datetime import datetime
from backend.plugins.templates.base_plugin import BasePlugin


class SupportPluginTemplate(BasePlugin):
    def __init__(self):
        super().__init__(name="Support Plugin")

    async def create_ticket(self, issue: str):
        return {
            "issue": issue,
            "status": "open",
            "timestamp": datetime.utcnow().isoformat()
        }


support_plugin_template = SupportPluginTemplate()