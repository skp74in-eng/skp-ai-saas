class InferencePipeline:
    async def infer(self, prompt: str):
        return {
            "prompt": prompt,
            "result": "Inference completed"
        }


inference_pipeline = InferencePipeline()