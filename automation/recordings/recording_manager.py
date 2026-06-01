class RecordingManager:
    async def create_recording(self, name: str):
        return {
            "recording": name,
            "status": "created"
        }

recording_manager = RecordingManager()