from datetime import datetime


class SupportPlugin:
    def __init__(self):
        self.name = "Support Plugin"

    async def create_ticket(self, issue: str):
        return {
            "issue": issue,
            "status": "open",
            "created_at": datetime.utcnow().isoformat()
        }


plugin = SupportPlugin()