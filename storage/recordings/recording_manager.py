from datetime import datetime

class RecordingManager:
    async def create_recording(self, source: str):
        return {
            "source": source,
            "status": "started",
            "timestamp": datetime.utcnow().isoformat()
        }

    async def stop_recording(self):
        return {"status": "stopped"}

recording_manager = RecordingManager()