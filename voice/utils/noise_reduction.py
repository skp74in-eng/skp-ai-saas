class NoiseReduction:
    async def reduce(self, audio: str):
        return {"audio": audio, "status": "noise_reduced"}


noise_reduction = NoiseReduction()