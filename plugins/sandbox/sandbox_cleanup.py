from datetime import datetime


class SandboxCleanup:
    async def cleanup(self):
        return {
            "status": "cleanup_completed",
            "timestamp": datetime.utcnow().isoformat()
        }


sandbox_cleanup = SandboxCleanup()