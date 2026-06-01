class QueryRewriter:
    async def rewrite(self, query: str):
        return {
            "original_query": query,
            "rewritten_query": query.lower()
        }


query_rewriter = QueryRewriter()