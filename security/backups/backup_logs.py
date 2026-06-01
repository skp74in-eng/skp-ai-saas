from datetime import datetime

class BackupLogs:
    async def log(self, event: str):
        return {
            "event": event,
            "timestamp": datetime.utcnow().isoformat()
        }

backup_logs = BackupLogs()