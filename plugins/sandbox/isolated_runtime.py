from datetime import datetime


class SandboxManager:
    async def initialize(self):
        return {
            "status": "sandbox_initialized",
            "timestamp": datetime.utcnow().isoformat()
        }


sandbox_manager = SandboxManager()