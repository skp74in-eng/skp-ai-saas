class SFTTrainer:
    async def supervised_fine_tuning(self, model_name: str):
        return {
            "model": model_name,
            "status": "sft_completed"
        }


sft_trainer = SFTTrainer()