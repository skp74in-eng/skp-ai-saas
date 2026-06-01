class TuningConfig:
    async def get_config(self):
        return {
            "learning_rate": 0.0001,
            "batch_size": 16,
            "epochs": 5
        }


tuning_config = TuningConfig()