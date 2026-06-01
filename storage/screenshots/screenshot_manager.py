from datetime import datetime

class ScreenshotManager:
    async def capture_request(self, source: str):
        return {
            "source": source,
            "status": "requested",
            "timestamp": datetime.utcnow().isoformat()
        }

screenshot_manager = ScreenshotManager()