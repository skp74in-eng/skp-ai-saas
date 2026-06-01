class Pyttsx3TTS:
    async def speak(self, text: str):
        return {
            "engine": "pyttsx3",
            "text": text,
            "status": "spoken"
        }


pyttsx3_tts = Pyttsx3TTS()