class ScreenshotStorage:
    async def save(self, file_name: str):
        return {
            "file": file_name,
            "stored": True
        }

screenshot_storage = ScreenshotStorage()