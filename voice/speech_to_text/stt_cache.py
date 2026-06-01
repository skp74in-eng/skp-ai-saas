class STTCache:
    def __init__(self):
        self.cache = {}

    async def save(self, key: str, transcript: str):
        self.cache[key] = transcript

        return {
            "key": key,
            "status": "cached"
        }

    async def get(self, key: str):
        return self.cache.get(key)


stt_cache = STTCache()