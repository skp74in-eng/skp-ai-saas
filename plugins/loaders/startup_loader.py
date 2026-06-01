from datetime import datetime


class StartupLoader:
    async def startup_plugins(self):
        return {
            "status": "startup_completed",
            "timestamp": datetime.utcnow().isoformat()
        }


startup_loader = StartupLoader()