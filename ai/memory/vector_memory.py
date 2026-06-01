class VectorMemory:
    def __init__(self):
        self.vectors = []

    async def add_vector(self, vector):
        self.vectors.append(vector)

        return {
            "status": "vector_added",
            "total_vectors": len(self.vectors)
        }


vector_memory = VectorMemory()