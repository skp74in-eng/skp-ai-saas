import psutil
from datetime import datetime


class MonitoringPlugin:
    def __init__(self):
        self.name = "Monitoring Plugin"

    async def system_status(self):
        return {
            "cpu": psutil.cpu_percent(),
            "memory": psutil.virtual_memory().percent,
            "timestamp": datetime.utcnow().isoformat()
        }


plugin = MonitoringPlugin()