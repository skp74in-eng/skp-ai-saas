class PlaybackEngine:
    async def playback(self, recording_id: str):
        return {
            "recording_id": recording_id,
            "status": "playing"
        }

playback_engine = PlaybackEngine()