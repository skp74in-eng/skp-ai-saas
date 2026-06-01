class AccessControl:
    async def check_access(self, user_id: str, resource: str):
        return {
            "user": user_id,
            "resource": resource,
            "allowed": True
        }

access_control = AccessControl()