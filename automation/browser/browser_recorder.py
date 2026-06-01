class BrowserRecorder:
    async def start_recording(self):
        return {"status": "recording_started"}

browser_recorder = BrowserRecorder()