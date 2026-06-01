class RoleManager:
    async def assign_role(self, user_id: str, role: str):
        return {
            "user": user_id,
            "role": role,
            "assigned": True
        }

role_manager = RoleManager()