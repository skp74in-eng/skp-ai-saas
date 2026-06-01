from datetime import datetime
from backend.plugins.templates.base_plugin import BasePlugin


class APIPluginTemplate(BasePlugin):
    def __init__(self):
        super().__init__(name="API Plugin")

    async def api_request(self, endpoint: str):
        return {
            "endpoint": endpoint,
            "status": "success",
            "timestamp": datetime.utcnow().isoformat()
        }


api_plugin_template = APIPluginTemplate()