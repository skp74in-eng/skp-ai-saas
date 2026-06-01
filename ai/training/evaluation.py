class Evaluation:
    async def evaluate_model(self, model_name: str):
        return {
            "model": model_name,
            "accuracy": 95.2
        }


evaluation = Evaluation()