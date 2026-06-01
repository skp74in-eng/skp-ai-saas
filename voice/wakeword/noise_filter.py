class NoiseFilter:
    async def filter_noise(self, audio: str):
        return {
            "audio": audio,
            "status": "noise_filtered"
        }


noise_filter = NoiseFilter()