class SecureStorage:
    async def store_secret(self, name: str):
        return {
            "secret": name,
            "status": "stored"
        }

secure_storage = SecureStorage()