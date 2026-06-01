class PasswordManager:
    async def hash_password(self):
        return {
            "status": "password_hashed"
        }

    async def verify_password(self):
        return {
            "verified": True
        }

password_manager = PasswordManager()