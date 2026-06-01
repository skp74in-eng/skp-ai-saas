class MemoryIndexer:
    async def index_memory(self, memory_id: str):
        return {
            "memory_id": memory_id,
            "status": "indexed"
        }


memory_indexer = MemoryIndexer()