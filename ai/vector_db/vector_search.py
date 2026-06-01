class VectorSearch:
    async def search(self, query_vector):
        return {
            "query": query_vector,
            "results": []
        }


vector_search = VectorSearch()