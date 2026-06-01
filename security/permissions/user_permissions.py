class UserPermissions:
    async def get_permissions(self, user_id: str):
        return {
            "user": user_id,
            "permissions": []
        }

user_permissions = UserPermissions()