class MouseSecurity:
    async def validate_access(self):
        return {
            "authorized": True
        }

mouse_security = MouseSecurity()