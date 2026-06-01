from datetime import datetime


class AnalyticsPlugin:
    def __init__(self):
        self.name = "Analytics Plugin"

    async def collect_metrics(self):
        return {
            "users": 0,
            "requests": 0,
            "timestamp": datetime.utcnow().isoformat()
        }

    async def dashboard(self):
        return {
            "cpu": "normal",
            "memory": "stable"
        }


plugin = AnalyticsPlugin()