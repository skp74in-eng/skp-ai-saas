class RegisterService:
    async def register(self, username: str):
        return {
            "user": username,
            "status": "registration_requested"
        }

register_service = RegisterService()