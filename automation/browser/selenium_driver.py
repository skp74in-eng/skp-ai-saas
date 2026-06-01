class SeleniumDriver:
    async def start(self):
        return {"driver": "selenium", "status": "started"}

    async def stop(self):
        return {"driver": "selenium", "status": "stopped"}

selenium_driver = SeleniumDriver()