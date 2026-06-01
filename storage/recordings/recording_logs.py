from datetime import datetime

class RecordingLogs:
    async def log(self, event: str):
        return {
            "event": event,
            "time": datetime.utcnow().isoformat()
        }

recording_logs = RecordingLogs()