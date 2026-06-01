class EmbeddingIndex:
    def __init__(self):
        self.index = []

    async def add_embedding(self, embedding):
        self.index.append(embedding)

        return {
            "status": "indexed",
            "total": len(self.index)
        }


embedding_index = EmbeddingIndex()