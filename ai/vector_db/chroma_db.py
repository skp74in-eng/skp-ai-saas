from datetime import datetime


class ChromaDB:
    async def connect(self):
        return {
            "database": "ChromaDB",
            "status": "connected",
            "timestamp": datetime.utcnow().isoformat()
        }


chroma_db = ChromaDB()