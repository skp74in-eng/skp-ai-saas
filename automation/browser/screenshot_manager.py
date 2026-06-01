class ScreenshotManager:
    async def capture(self):
        return {"status": "captured"}

screenshot_manager = ScreenshotManager()