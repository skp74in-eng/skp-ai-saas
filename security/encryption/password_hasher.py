class PasswordHasher:
    async def hash_password(self):
        return {
            "status": "password_hashed"
        }

    async def verify_password(self):
        return {
            "verified": True
        }

password_hasher = PasswordHasher()