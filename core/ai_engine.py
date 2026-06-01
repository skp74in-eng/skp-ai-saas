from services.ai_router import AIRouter


class AIEngine:
    def __init__(self):
        self.router = AIRouter()

    async def generate_response(self, prompt: str, provider: str = "groq"):
        return await self.router.generate(prompt, provider)


ai_engine = AIEngine()