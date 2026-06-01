from datetime import datetime


class ShortTermMemory:
    def __init__(self):
        self.memory = []

    async def add(self, item: str):
        self.memory.append(item)

        return {
            "status": "stored",
            "memory_type": "short_term",
            "timestamp": datetime.utcnow().isoformat()
        }


short_term_memory = ShortTermMemory()