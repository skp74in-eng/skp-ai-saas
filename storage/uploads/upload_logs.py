from datetime import datetime

class UploadLogs:
    async def log(self, event: str):
        return {
            "event": event,
            "timestamp": datetime.utcnow().isoformat()
        }

upload_logs = UploadLogs()