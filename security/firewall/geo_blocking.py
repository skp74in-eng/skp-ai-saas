class GeoBlocking:
    async def check_region(self, country: str):
        return {
            "country": country,
            "allowed": True
        }

geo_blocking = GeoBlocking()