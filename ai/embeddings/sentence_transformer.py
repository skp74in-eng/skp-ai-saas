class SentenceTransformerEngine:
    async def transform(self, sentence: str):
        return {
            "sentence": sentence,
            "vector": [0.5, 0.8, 0.2]
        }


sentence_transformer = SentenceTransformerEngine()