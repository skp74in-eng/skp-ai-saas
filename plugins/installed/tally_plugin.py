from datetime import datetime


class TallyPlugin:
    def __init__(self):
        self.name = "Tally Plugin"

    async def sync_tally(self):
        return {
            "status": "synced",
            "timestamp": datetime.utcnow().isoformat()
        }


plugin = TallyPlugin()