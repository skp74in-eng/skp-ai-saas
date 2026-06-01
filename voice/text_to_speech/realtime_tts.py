class RealtimeTTS:
    async def stream_voice(self, text: str):
        return {
            "text": text,
            "mode": "realtime_streaming"
        }


realtime_tts = RealtimeTTS()