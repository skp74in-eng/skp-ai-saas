class RecordingSecurity:
    async def scan(self, file_name: str):
        return {
            "file": file_name,
            "safe": True
        }

recording_security = RecordingSecurity()