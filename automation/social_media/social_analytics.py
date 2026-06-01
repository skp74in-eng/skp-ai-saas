from datetime import datetime


class SocialAnalytics:
    async def overview(self):
        return {
            "followers": 0,
            "engagement": 0,
            "reach": 0,
            "generated_at": datetime.utcnow().isoformat()
        }


social_analytics = SocialAnalytics()