class TrainingScheduler:
    async def schedule_training(self, model_name: str, time: str):
        return {
            "model": model_name,
            "scheduled_time": time,
            "status": "scheduled"
        }


training_scheduler = TrainingScheduler()