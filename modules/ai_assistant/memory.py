import uuid
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class MemoryManager:

    def __init__(self):

        self.memories = []

    def save_memory(
        self,
        category: str,
        content: str
    ):

        memory = {
            "memory_id": str(uuid.uuid4()),
            "category": category,
            "content": content,
            "created_at": datetime.utcnow().isoformat()
        }

        self.memories.append(memory)

        logger.info(
            f"Memory saved: {category}"
        )

        return memory

    def search_memory(
        self,
        keyword: str
    ):

        results = [
            memory for memory in self.memories
            if keyword.lower()
            in memory["content"].lower()
        ]

        return results

    def get_all_memories(self):

        return self.memories