class EmbeddingCache:
    def __init__(self):
        self.cache = {}

    async def set(self, key: str, value):
        self.cache[key] = value

        return {
            "status": "cached",
            "key": key
        }

    async def get(self, key: str):
        return self.cache.get(key)


embedding_cache = EmbeddingCache()