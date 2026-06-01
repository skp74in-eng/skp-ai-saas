class BiometricAuth:
    async def verify(self):
        return {
            "verified": True
        }

biometric_auth = BiometricAuth()