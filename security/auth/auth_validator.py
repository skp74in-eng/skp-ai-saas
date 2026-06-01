class AuthValidator:
    async def validate(self):
        return {
            "valid": True
        }

auth_validator = AuthValidator()