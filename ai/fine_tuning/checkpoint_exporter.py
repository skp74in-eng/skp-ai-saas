from datetime import datetime


class CheckpointExporter:
    async def export_checkpoint(self, model_name: str):
        return {
            "model": model_name,
            "status": "exported",
            "timestamp": datetime.utcnow().isoformat()
        }


checkpoint_exporter = CheckpointExporter()