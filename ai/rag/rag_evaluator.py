class RAGEvaluator:
    async def evaluate(self, response: str):
        return {
            "response": response,
            "score": 95
        }


rag_evaluator = RAGEvaluator()