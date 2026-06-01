class KnowledgeBase:
    def __init__(self):
        self.knowledge = {}

    async def add_knowledge(self, topic: str, content: str):
        self.knowledge[topic] = content

        return {
            "topic": topic,
            "status": "stored"
        }


knowledge_base = KnowledgeBase()