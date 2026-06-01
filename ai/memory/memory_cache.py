class MemoryCache:
    def __init__(self):
        self.cache = {}

    async def set(self, key: str, value):
        self.cache[key] = value

        return {
            "key": key,
            "status": "cached"
        }

    async def get(self, key: str):
        return self.cache.get(key)


memory_cache = MemoryCache()