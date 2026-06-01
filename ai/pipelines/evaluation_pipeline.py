class EvaluationPipeline:
    async def evaluate(self, model_name: str):
        return {
            "model": model_name,
            "score": 97.5
        }


evaluation_pipeline = EvaluationPipeline()