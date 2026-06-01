class PlaywrightDriver:
    async def start(self):
        return {"driver": "playwright", "status": "started"}

    async def stop(self):
        return {"driver": "playwright", "status": "stopped"}

playwright_driver = PlaywrightDriver()