from datetime import datetime
from backend.plugins.templates.base_plugin import BasePlugin


class WebhookPluginTemplate(BasePlugin):
    def __init__(self):
        super().__init__(name="Webhook Plugin")

    async def trigger_webhook(self, url: str, payload: dict):
        return {
            "url": url,
            "payload": payload,
            "status": "triggered",
            "timestamp": datetime.utcnow().isoformat()
        }


webhook_plugin_template = WebhookPluginTemplate()