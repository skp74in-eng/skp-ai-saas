class VectorIndexer:
    def __init__(self):
        self.index = []

    async def index_vector(self, vector):
        self.index.append(vector)

        return {
            "status": "indexed",
            "total_vectors": len(self.index)
        }


vector_indexer = VectorIndexer()