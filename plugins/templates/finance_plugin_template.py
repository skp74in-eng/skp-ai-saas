from datetime import datetime
from backend.plugins.templates.base_plugin import BasePlugin


class FinancePluginTemplate(BasePlugin):
    def __init__(self):
        super().__init__(name="Finance Plugin")

    async def calculate_profit(self, revenue: float, expense: float):
        return {
            "profit": revenue - expense,
            "timestamp": datetime.utcnow().isoformat()
        }


finance_plugin_template = FinancePluginTemplate()