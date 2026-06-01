class LoaderCache:
    def __init__(self):
        self.cache = {}

    async def set_cache(self, key: str, value):
        self.cache[key] = value

        return {
            "key": key,
            "status": "cached"
        }

    async def get_cache(self, key: str):
        return self.cache.get(key)


loader_cache = LoaderCache()