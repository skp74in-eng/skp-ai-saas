class ExportCompressor:
    async def compress(self, file_name: str):
        return {
            "file": file_name,
            "compressed": True
        }

export_compressor = ExportCompressor()