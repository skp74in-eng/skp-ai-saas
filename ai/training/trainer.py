from datetime import datetime


class Trainer:
    async def start_training(self, model_name: str):
        return {
            "model": model_name,
            "status": "training_started",
            "timestamp": datetime.utcnow().isoformat()
        }


trainer = Trainer()