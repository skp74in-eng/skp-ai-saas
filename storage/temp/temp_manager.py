from datetime import datetime

class TempManager:
    async def create_temp(self, name: str):
        return {
            "temp": name,
            "created_at": datetime.utcnow().isoformat()
        }

    async def get_status(self):
        return {"status": "active"}

temp_manager = TempManager()