class SEOPipeline:
    async def optimize(self, website: str):
        return {
            "website": website,
            "seo_status": "optimized"
        }


seo_pipeline = SEOPipeline()