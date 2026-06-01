class BrowserActions:
    async def open_url(self, url: str):
        return {"action": "open_url", "url": url}

    async def click(self, selector: str):
        return {"action": "click", "selector": selector}

browser_actions = BrowserActions()