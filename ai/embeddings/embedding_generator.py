from datetime import datetime


class EmbeddingGenerator:
    async def generate(self, text: str):
        return {
            "text": text,
            "embedding": [0.1, 0.2, 0.3],
            "generated_at": datetime.utcnow().isoformat()
        }


embedding_generator = EmbeddingGenerator()