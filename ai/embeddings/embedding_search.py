class EmbeddingSearch:
    async def search(self, query_vector):
        return {
            "query": query_vector,
            "results": []
        }


embedding_search = EmbeddingSearch()