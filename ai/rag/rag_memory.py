class RAGMemory:
    def __init__(self):
        self.memory = []

    async def store_interaction(self, interaction: str):
        self.memory.append(interaction)

        return {
            "status": "stored",
            "memory_size": len(self.memory)
        }


rag_memory = RAGMemory()