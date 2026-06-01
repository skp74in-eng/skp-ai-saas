class RecordingImporter:
    async def import_recording(self, filename: str):
        return {
            "file": filename,
            "status": "imported"
        }

recording_importer = RecordingImporter()