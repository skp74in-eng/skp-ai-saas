class MemoryRetriever:
    async def retrieve(self, key: str):
        return {
            "key": key,
            "result": "sample_memory"
        }


memory_retriever = MemoryRetriever()