class KeyboardSecurity:
    async def validate_access(self):
        return {
            "authorized": True
        }

keyboard_security = KeyboardSecurity()