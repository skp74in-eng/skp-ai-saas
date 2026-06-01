from datetime import datetime


class SandboxLogger:
    async def log(self, message: str):
        return {
            "message": message,
            "logged_at": datetime.utcnow().isoformat()
        }


sandbox_logger = SandboxLogger()