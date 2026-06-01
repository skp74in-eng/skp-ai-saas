class RecordingCleanup:
    async def cleanup(self):
        return {
            "cleanup": "completed"
        }

recording_cleanup = RecordingCleanup()