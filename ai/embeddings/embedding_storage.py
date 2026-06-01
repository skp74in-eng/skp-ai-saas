class EmbeddingStorage:
    def __init__(self):
        self.storage = {}

    async def store(self, key: str, embedding):
        self.storage[key] = embedding

        return {
            "status": "stored",
            "key": key
        }


embedding_storage = EmbeddingStorage()