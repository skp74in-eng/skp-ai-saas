from datetime import datetime


class LoaderMonitor:
    async def monitor(self):
        return {
            "status": "healthy",
            "checked_at": datetime.utcnow().isoformat()
        }


loader_monitor = LoaderMonitor()