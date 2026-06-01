class WakewordConfig:
    async def load_config(self):
        return {
            "wakeword": "SKP",
            "sensitivity": 0.7,
            "language": "en"
        }


wakeword_config = WakewordConfig()