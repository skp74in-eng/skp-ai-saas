from datetime import datetime


class QdrantDB:
    async def connect(self):
        return {
            "database": "Qdrant",
            "status": "connected",
            "timestamp": datetime.utcnow().isoformat()
        }


qdrant_db = QdrantDB()