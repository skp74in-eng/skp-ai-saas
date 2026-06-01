from datetime import datetime


class PineconeDB:
    async def connect(self):
        return {
            "database": "Pinecone",
            "status": "connected",
            "timestamp": datetime.utcnow().isoformat()
        }


pinecone_db = PineconeDB()