from datetime import datetime
from typing import Dict, Any


class BasePlugin:
    def __init__(self, name: str, version: str = "1.0.0"):
        self.name = name
        self.version = version
        self.status = "initialized"

    async def initialize(self) -> Dict[str, Any]:
        self.status = "running"

        return {
            "plugin": self.name,
            "version": self.version,
            "status": self.status,
            "timestamp": datetime.utcnow().isoformat()
        }

    async def shutdown(self):
        self.status = "stopped"

        return {
            "plugin": self.name,
            "status": self.status
        }