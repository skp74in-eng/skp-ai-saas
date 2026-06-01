class MultimodalPipeline:
    async def process(self, text: str, image: str):
        return {
            "text": text,
            "image": image,
            "status": "multimodal_processed"
        }


multimodal_pipeline = MultimodalPipeline()