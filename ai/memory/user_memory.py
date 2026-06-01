class UserMemory:
    def __init__(self):
        self.users = {}

    async def save_user_data(self, user_id: str, data: dict):
        self.users[user_id] = data

        return {
            "user": user_id,
            "status": "saved"
        }


user_memory = UserMemory()