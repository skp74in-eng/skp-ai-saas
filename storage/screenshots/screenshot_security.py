class ScreenshotSecurity:
    async def scan(self, file_name: str):
        return {
            "file": file_name,
            "safe": True
        }

screenshot_security = ScreenshotSecurity()