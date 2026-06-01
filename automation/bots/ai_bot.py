class AIBot:
    async def process(self, query: str):
        return {
            "query": query,
            "status": "processed"
        }

ai_bot = AIBot()