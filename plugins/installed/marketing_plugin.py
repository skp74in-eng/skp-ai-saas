from datetime import datetime


class MarketingPlugin:
    def __init__(self):
        self.name = "Marketing Plugin"

    async def campaign_report(self):
        return {
            "campaigns": 0,
            "leads": 0,
            "generated_at": datetime.utcnow().isoformat()
        }


plugin = MarketingPlugin()