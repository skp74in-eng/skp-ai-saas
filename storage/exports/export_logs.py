from datetime import datetime

class ExportLogs:
    async def log(self, message: str):
        return {
            "message": message,
            "time": datetime.utcnow().isoformat()
        }

export_logs = ExportLogs()