class EmbeddingValidator:
    async def validate(self, embedding):
        return {
            "valid": True,
            "embedding_length": len(embedding)
        }


embedding_validator = EmbeddingValidator()