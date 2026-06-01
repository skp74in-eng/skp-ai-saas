class EmbeddingRouter:
    async def route(self, embedding_type: str):
        return {
            "embedding_type": embedding_type,
            "status": "routed"
        }


embedding_router = EmbeddingRouter()