class TokenBlacklist:
    async def blacklist(self, token_id: str):
        return {
            "token": token_id,
            "blacklisted": True
        }

token_blacklist = TokenBlacklist()