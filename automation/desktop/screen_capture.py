class ScreenCapture:
    async def capture(self):
        return {
            "status": "captured",
            "file": "screenshot.png"
        }

screen_capture = ScreenCapture()