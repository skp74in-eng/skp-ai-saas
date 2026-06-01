class ReRanker:
    async def rerank(self, results: list):
        return {
            "results": results,
            "status": "reranked"
        }


reranker = ReRanker()