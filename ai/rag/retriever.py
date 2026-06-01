class Retriever:
    async def retrieve(self, query: str):
        return {
            "query": query,
            "documents": []
        }


retriever = Retriever()