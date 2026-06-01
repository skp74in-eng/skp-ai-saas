class SemanticMemory:
    def __init__(self):
        self.knowledge = {}

    async def store_fact(self, topic: str, data: str):
        self.knowledge[topic] = data

        return {
            "topic": topic,
            "status": "stored"
        }


semantic_memory = SemanticMemory()