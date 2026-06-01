class TwoFactorAuth:
    async def generate_code(self):
        return {
            "status": "otp_generated"
        }

two_factor_auth = TwoFactorAuth()