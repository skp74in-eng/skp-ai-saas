class LiveTranscriber:
    async def transcribe_live(self, audio: str):
        return {
            "audio": audio,
            "transcript": "Live transcription generated"
        }


live_transcriber = LiveTranscriber()