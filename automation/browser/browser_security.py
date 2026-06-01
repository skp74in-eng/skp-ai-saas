class BrowserSecurity:
    async def validate_url(self, url: str):
        return {
            "url": url,
            "safe": True
        }

browser_security = BrowserSecurity()