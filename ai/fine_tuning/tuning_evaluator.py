class TuningEvaluator:
    async def evaluate(self, model_name: str):
        return {
            "model": model_name,
            "score": 96.4
        }


tuning_evaluator = TuningEvaluator()