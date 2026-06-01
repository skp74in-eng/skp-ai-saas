from datetime import datetime


class RAGPipeline:
    async def run(self, query: str):
        return {
            "pipeline": "RAG",
            "query": query,
            "status": "completed",
            "timestamp": datetime.utcnow().isoformat()
        }


rag_pipeline = RAGPipeline()