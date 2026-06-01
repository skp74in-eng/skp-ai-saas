class HybridSearch:
    async def search(self, query: str):
        return {
            "query": query,
            "hybrid_results": []
        }


hybrid_search = HybridSearch()