class KeyManager:
    async def create_key(self, key_name: str):
        return {
            "key": key_name,
            "status": "created"
        }

key_manager = KeyManager()