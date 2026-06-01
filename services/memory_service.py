class MemoryService:

    memory_store = {}

    @staticmethod
    def save(user_id: str, key: str, value):

        if user_id not in MemoryService.memory_store:
            MemoryService.memory_store[user_id] = {}

        MemoryService.memory_store[user_id][key] = value

    @staticmethod
    def get(user_id: str, key: str):

        return MemoryService.memory_store.get(user_id, {}).get(key)

    @staticmethod
    def clear(user_id: str):

        if user_id in MemoryService.memory_store:
            del MemoryService.memory_store[user_id]