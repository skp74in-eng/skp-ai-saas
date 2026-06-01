from datetime import datetime


class WakewordLogger:
    async def log(self, event: str):
        return {
            "event": event,
            "logged_at": datetime.utcnow().isoformat()
        }


wakeword_logger = WakewordLogger()