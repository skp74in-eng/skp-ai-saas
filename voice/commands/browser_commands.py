class BrowserCommands:
    async def open_website(self, url: str):
        return {
            "url": url,
            "browser_status": "opened"
        }


browser_commands = BrowserCommands()