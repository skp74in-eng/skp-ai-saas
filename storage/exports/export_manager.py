from datetime import datetime

class ExportManager:
    async def create_export(self, export_type: str):
        return {
            "type": export_type,
            "status": "created",
            "timestamp": datetime.utcnow().isoformat()
        }

export_manager = ExportManager()