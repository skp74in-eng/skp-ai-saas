from datetime import datetime

class ScreenshotLogs:
    async def log(self, event: str):
        return {
            "event": event,
            "timestamp": datetime.utcnow().isoformat()
        }

screenshot_logs = ScreenshotLogs()