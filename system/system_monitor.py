from datetime import datetime


class SystemMonitor:
    async def health(self):
        return {
            "cpu": "normal",
            "memory": "normal",
            "disk": "normal",
            "timestamp": datetime.utcnow().isoformat()
        }


system_monitor = SystemMonitor()