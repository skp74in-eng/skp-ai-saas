class TokenEncryption:
    async def encrypt(self, token: str):
        return {
            "status": "encrypted"
        }

    async def decrypt(self, token: str):
        return {
            "status": "decrypted"
        }

token_encryption = TokenEncryption()