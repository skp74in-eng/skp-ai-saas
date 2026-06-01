class TokenValidator:
    async def validate(self, token: str):
        return {
            "valid": True
        }

token_validator = TokenValidator()