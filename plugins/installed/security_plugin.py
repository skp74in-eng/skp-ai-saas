from datetime import datetime


class SecurityPlugin:
    def __init__(self):
        self.name = "Security Plugin"

    async def scan_system(self):
        return {
            "threats_found": 0,
            "status": "secure",
            "scanned_at": datetime.utcnow().isoformat()
        }


plugin = SecurityPlugin()