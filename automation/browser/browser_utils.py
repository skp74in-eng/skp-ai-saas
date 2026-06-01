class BrowserUtils:
    async def health_check(self):
        return {"browser": "healthy"}

browser_utils = BrowserUtils()