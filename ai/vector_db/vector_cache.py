class VectorCache:
    def __init__(self):
        self.cache = {}

    async def set_cache(self, key: str, value):
        self.cache[key] = value

        return {
            "status": "cached",
            "key": key
        }

    async def get_cache(self, key: str):
        return self.cache.get(key)


vector_cache = VectorCache()