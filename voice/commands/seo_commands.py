class SEOCommands:
    async def optimize_site(self, site: str):
        return {
            "site": site,
            "seo_status": "optimized"
        }


seo_commands = SEOCommands()