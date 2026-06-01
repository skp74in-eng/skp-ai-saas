class RecordingExporter:
    async def export(self, recording_id: str):
        return {
            "recording_id": recording_id,
            "status": "exported"
        }

recording_exporter = RecordingExporter()