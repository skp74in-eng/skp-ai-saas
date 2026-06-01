class MacroRecorder:
    async def start_recording(self):
        return {"status": "recording_started"}

    async def stop_recording(self):
        return {"status": "recording_stopped"}

macro_recorder = MacroRecorder()