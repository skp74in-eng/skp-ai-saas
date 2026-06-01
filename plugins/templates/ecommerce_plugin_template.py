from datetime import datetime
from backend.plugins.templates.base_plugin import BasePlugin


class EcommercePluginTemplate(BasePlugin):
    def __init__(self):
        super().__init__(name="Ecommerce Plugin")

    async def create_order(self, order_data: dict):
        return {
            "order": order_data,
            "status": "created",
            "timestamp": datetime.utcnow().isoformat()
        }


ecommerce_plugin_template = EcommercePluginTemplate()