class PageMonitor:
    async def monitor(self, url: str):
        return {"url": url, "status": "monitoring"}

page_monitor = PageMonitor()