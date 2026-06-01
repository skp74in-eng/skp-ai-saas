class SandboxStorage:
    def __init__(self):
        self.storage = {}

    async def save_data(self, key: str, value):
        self.storage[key] = value

        return {
            "key": key,
            "status": "saved"
        }


sandbox_storage = SandboxStorage()