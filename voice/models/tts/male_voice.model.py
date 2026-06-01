from datetime import datetime


class MaleVoiceModel:
    def __init__(self):
        self.name = "male_voice"

    async def load(self):
        return {
            "model": self.name,
            "type": "tts_voice",
            "gender": "male",
            "status": "loaded",
            "timestamp": datetime.utcnow().isoformat()
        }

    async def synthesize(self, text: str):
        return {
            "voice": "male",
            "text": text,
            "audio": "male_voice_output.wav"
        }


male_voice_model = MaleVoiceModel()