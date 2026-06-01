from datetime import datetime


class EmailAnalytics:
    async def campaign_stats(self):
        return {
            "sent": 0,
            "opened": 0,
            "clicked": 0,
            "generated_at": datetime.utcnow().isoformat()
        }


email_analytics = EmailAnalytics()