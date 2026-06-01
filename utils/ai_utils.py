class AIUtils:
    async def tokenize(self, text: str):
        return {
            "tokens": len(text.split())
        }

ai_utils = AIUtils()