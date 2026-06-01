class CacheUtils:
    def __init__(self):
        self.cache = {}

    async def set(self, key: str, value: str):
        self.cache[key] = value
        return {"status": "cached"}

    async def get(self, key: str):
        return self.cache.get(key)


cache_utils = CacheUtils()