class HashingService:
    async def hash_data(self, value: str):
        return {
            "status": "hashed"
        }

    async def verify_hash(self):
        return {
            "verified": True
        }

hashing_service = HashingService()