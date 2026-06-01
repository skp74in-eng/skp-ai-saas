class SemanticSearch:
    async def semantic_query(self, query: str):
        return {
            "query": query,
            "semantic_matches": []
        }


semantic_search = SemanticSearch()