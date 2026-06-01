class TTSCache:
    def __init__(self):
        self.cache = {}

    async def save(self, key: str, audio_file: str):
        self.cache[key] = audio_file

        return {
            "key": key,
            "status": "cached"
        }

    async def get(self, key: str):
        return self.cache.get(key)


tts_cache = TTSCache()