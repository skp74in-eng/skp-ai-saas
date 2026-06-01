class SecureTokens:
    async def issue(self):
        return {
            "status": "issued"
        }

secure_tokens = SecureTokens()