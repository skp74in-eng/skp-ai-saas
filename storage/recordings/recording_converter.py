class RecordingConverter:
    async def convert(self, file_path: str, format_type: str):
        return {
            "file": file_path,
            "format": format_type,
            "converted": True
        }

recording_converter = RecordingConverter()