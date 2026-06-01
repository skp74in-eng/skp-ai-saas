from datetime import datetime


class CheckpointManager:
    async def save_checkpoint(self, model_name: str):
        return {
            "model": model_name,
            "status": "checkpoint_saved",
            "timestamp": datetime.utcnow().isoformat()
        }


checkpoint_manager = CheckpointManager()