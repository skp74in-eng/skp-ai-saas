class RealtimeSTT:
    async def stream_transcription(self):
        return {
            "mode": "realtime",
            "status": "streaming"
        }


realtime_stt = RealtimeSTT()