class ScreenshotCapture:
    async def capture(self, target: str):
        return {
            "target": target,
            "captured": True
        }

screenshot_capture = ScreenshotCapture()