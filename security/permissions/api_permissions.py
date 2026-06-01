class APIPermissions:
    async def validate_api_access(self, api_name: str):
        return {
            "api": api_name,
            "allowed": True
        }

api_permissions = APIPermissions()