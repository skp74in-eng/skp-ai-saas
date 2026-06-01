class RecordingCompressor:
    async def compress(self, file_path: str):
        return {
            "file": file_path,
            "compressed": True
        }

recording_compressor = RecordingCompressor()