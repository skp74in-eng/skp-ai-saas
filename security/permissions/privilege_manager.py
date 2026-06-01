class PrivilegeManager:
    async def elevate(self, role: str):
        return {
            "role": role,
            "processed": True
        }

privilege_manager = PrivilegeManager()