class WhisperSTT:
    async def transcribe(self, audio_path: str):
        return {
            "engine": "Whisper",
            "audio": audio_path,
            "text": "Transcribed using Whisper"
        }


whisper_stt = WhisperSTT()