from datetime import datetime

class AuthLogs:
    async def log(self, event: str):
        return {
            "event": event,
            "logged_at": datetime.utcnow().isoformat()
        }

auth_logs = AuthLogs()