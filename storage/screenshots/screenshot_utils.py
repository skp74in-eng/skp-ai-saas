class ScreenshotUtils:
    async def health_check(self):
        return {
            "screenshot_system": "healthy"
        }

screenshot_utils = ScreenshotUtils()