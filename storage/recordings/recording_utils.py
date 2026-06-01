class RecordingUtils:
    async def health_check(self):
        return {
            "recording_system": "healthy"
        }

recording_utils = RecordingUtils()