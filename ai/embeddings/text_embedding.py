class TextEmbedding:
    async def create_embedding(self, text: str):
        return {
            "text": text,
            "embedding": [0.11, 0.22, 0.33]
        }


text_embedding = TextEmbedding()