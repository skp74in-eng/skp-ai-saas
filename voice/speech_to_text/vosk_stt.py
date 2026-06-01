class VoskSTT:
    async def transcribe(self, audio_path: str):
        return {
            "engine": "Vosk",
            "audio": audio_path,
            "text": "Speech recognized by Vosk"
        }


vosk_stt = VoskSTT()