class ActivityLogger:
    async def log_activity(self, activity: str):
        return {
            "activity": activity,
            "logged": True
        }

activity_logger = ActivityLogger()