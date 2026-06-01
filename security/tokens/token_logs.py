from datetime import datetime

class TokenLogs:
    async def log(self, event: str):
        return {
            "event": event,
            "logged_at": datetime.utcnow().isoformat()
        }

token_logs = TokenLogs()