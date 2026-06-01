from datetime import datetime

class SchedulerUtils:
    async def health_check(self):
        return {
            "scheduler": "healthy",
            "timestamp": datetime.utcnow().isoformat()
        }

scheduler_utils = SchedulerUtils()