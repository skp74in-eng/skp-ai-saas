class ScreenLocator:
    async def locate_region(self, region_name: str):
        return {
            "region": region_name,
            "found": True
        }

screen_locator = ScreenLocator()