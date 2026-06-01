class PorcupineEngine:
    async def initialize(self):
        return {
            "engine": "Porcupine",
            "status": "ready"
        }


porcupine_engine = PorcupineEngine()