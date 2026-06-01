class PermissionValidator:
    async def validate(self):
        return {
            "valid": True
        }

permission_validator = PermissionValidator()