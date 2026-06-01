class LoginService:
    async def login(self, username: str):
        return {
            "user": username,
            "status": "login_requested"
        }

login_service = LoginService()