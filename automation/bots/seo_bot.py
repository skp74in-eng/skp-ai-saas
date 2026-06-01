class SEOBot:
    async def audit(self, website: str):
        return {
            "website": website,
            "status": "audited"
        }

seo_bot = SEOBot()