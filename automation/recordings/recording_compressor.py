class RecordingCompressor:
    async def compress(self, recording_id: str):
        return {
            "recording_id": recording_id,
            "status": "compressed"
        }

recording_compressor = RecordingCompressor()