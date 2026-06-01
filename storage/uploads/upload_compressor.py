class UploadCompressor:
    async def compress(self, filename: str):
        return {
            "file": filename,
            "compressed": True
        }

upload_compressor = UploadCompressor()