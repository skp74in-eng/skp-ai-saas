from datetime import datetime


class LongTermMemory:
    def __init__(self):
        self.storage = {}

    async def save(self, key: str, value: str):
        self.storage[key] = value

        return {
            "status": "saved",
            "memory_type": "long_term",
            "timestamp": datetime.utcnow().isoformat()
        }


long_term_memory = LongTermMemory()