from datetime import datetime


class MilvusDB:
    async def connect(self):
        return {
            "database": "Milvus",
            "status": "connected",
            "timestamp": datetime.utcnow().isoformat()
        }


milvus_db = MilvusDB()