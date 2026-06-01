from datetime import datetime


class MemoryCleaner:
    async def cleanup(self):
        return {
            "status": "memory_cleaned",
            "timestamp": datetime.utcnow().isoformat()
        }


memory_cleaner = MemoryCleaner()