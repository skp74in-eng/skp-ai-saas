class RealtimeProcessor:
    async def process(self, audio_chunk: str):
        return {
            "audio_chunk": audio_chunk,
            "status": "processed"
        }


realtime_processor = RealtimeProcessor()