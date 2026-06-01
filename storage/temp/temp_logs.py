from datetime import datetime

class TempLogs:
    async def log(self, message: str):
        return {
            "message": message,
            "timestamp": datetime.utcnow().isoformat()
        }

temp_logs = TempLogs()