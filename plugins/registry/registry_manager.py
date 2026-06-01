from datetime import datetime


class RegistryManager:
    def __init__(self):
        self.registry_name = "SKP AI Registry"

    async def status(self):
        return {
            "registry": self.registry_name,
            "status": "active",
            "timestamp": datetime.utcnow().isoformat()
        }


registry_manager = RegistryManager()