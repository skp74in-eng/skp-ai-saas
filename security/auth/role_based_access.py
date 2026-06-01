class RoleBasedAccess:
    async def check_role(self, role: str):
        return {
            "role": role,
            "authorized": True
        }

role_based_access = RoleBasedAccess()