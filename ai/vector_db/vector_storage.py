class VectorStorage:
    def __init__(self):
        self.storage = {}

    async def store_vector(self, key: str, vector):
        self.storage[key] = vector

        return {
            "status": "stored",
            "key": key
        }


vector_storage = VectorStorage()