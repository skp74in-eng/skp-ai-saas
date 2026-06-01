class RecordingStorage:
    async def save(self, file_name: str):
        return {
            "file": file_name,
            "stored": True
        }

recording_storage = RecordingStorage()